import os
import numpy as np
import rasterio
import cv2
from rasterio.windows import Window

class ImageRegistration:
    """
    Handles image registration between a georeferenced image and a non-georeferenced image.
    Detects tie points (GCPs) using feature matching (SIFT).
    """
    def __init__(self, ref_path: str, sens_path: str):
        """
        :param ref_path: Path to the georeferenced image (e.g., Sentinel-2 VRT)
        :param sens_path: Path to the non-georeferenced image
        """
        self.ref_path = ref_path
        self.sens_path = sens_path

    def _load_as_gray(self, path: str, flip_ud: bool = False):
        """Loads a VRT/TIF as a grayscale numpy array."""
        with rasterio.open(path) as src:
            # Read first band for matching
            data = src.read(1)
            
            # Normalize to 0-255 for OpenCV
            d_min, d_max = float(data.min()), float(data.max())
            if d_max > d_min:
                img_gray = (255.0 * (data.astype(np.float32) - d_min) / (d_max - d_min)).astype(np.uint8)
            else:
                img_gray = data.astype(np.uint8)
            
            if flip_ud:
                img_gray = np.flipud(img_gray)
            
            return img_gray, src.transform, src.width, src.height

    def find_tie_points(self, flip_sens: bool = True, max_points: int = 50, min_dist: float = 10.0):
        """
        Detects matches between ref and sens images.
        :param min_dist: Minimum distance in pixels between detected points to avoid clusters.
        :return: List of dicts with {col_sens, row_sens, x_ref, y_ref}
        """
        # 1. Load images
        img1, transform1, w1, h1 = self._load_as_gray(self.ref_path)
        img2, _, w2, h2 = self._load_as_gray(self.sens_path, flip_ud=flip_sens)

        # 2. Detect SIFT features
        sift = cv2.SIFT_create()
        kp1, des1 = sift.detectAndCompute(img1, None)
        kp2, des2 = sift.detectAndCompute(img2, None)

        if des1 is None or des2 is None:
            return []
        
        # 3. Match features
        bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=True)
        matches = bf.match(des1, des2)
        matches = sorted(matches, key=lambda x: x.distance)

        if len(matches) < 4:
            return []

        # 4. Homography filtering (RANSAC) to ensure geometric consistency
        src_pts = np.float32([kp2[m.trainIdx].pt for m in matches]).reshape(-1, 1, 2)
        dst_pts = np.float32([kp1[m.queryIdx].pt for m in matches]).reshape(-1, 1, 2)
        
        _, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
        matchesMask = mask.ravel().tolist()
        
        good_matches = [m for i, m in enumerate(matches) if matchesMask[i]]
        
        # 5. Extract results with proximity filtering
        results = []
        used_points_sens = []
        
        for m in good_matches:
            if len(results) >= max_points:
                break
                
            # Point in sensed image (img2)
            px2, py2 = kp2[m.trainIdx].pt
            
            # Check if this point is too close to already selected points
            too_close = False
            for prev_p in used_points_sens:
                dist = np.sqrt((px2 - prev_p[0])**2 + (py2 - prev_p[1])**2)
                if dist < min_dist:
                    too_close = True
                    break
            
            if too_close:
                continue

            # Point in ref image (img1)
            px1, py1 = kp1[m.queryIdx].pt
            
            # Convert px1, py1 (ref) to Map Coordinates (X, Y)
            x_ref, y_ref = transform1 * (px1, py1)

            # Restore original row coordinate if flipped
            row_sens = (h2 - 1 - py2) if flip_sens else py2
            col_sens = px2

            results.append({
                "id": f"P{len(results)+1}",
                "col_sens": col_sens,
                "row_sens": row_sens,
                "x_ref": x_ref,
                "y_ref": y_ref
            })
            used_points_sens.append((px2, py2))

        return results

    def save_gcp_file(self, points, output_path: str):
        """Saves points in the specific format requested by user."""
        header = f"{len(points)},1,0,0 #v2#"
        lines = [header]
        
        for p in points:
            # Format: Col Row X Y ID
            # Aligning with spaces as in user example
            line = f"{p['col_sens']:15.4f} {p['row_sens']:15.4f} {p['x_ref']:15.8f} {p['y_ref']:15.8f}   {p['id']}"
            lines.append(line)
            
        with open(output_path, "w") as f:
            f.write("\n".join(lines) + "\n")
