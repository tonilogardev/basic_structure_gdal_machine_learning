import rasterio
from rasterio.windows import Window
import torch

class SatelliteImageHandler:
    """
    Handles reading of satellite imagery using windowed reading to conserve memory.
    """
    def __init__(self, filepath: str):
        self.filepath = filepath

    def get_patch(self, row_off: int, col_off: int, width: int, height: int) -> torch.Tensor:
        """
        Extracts a patch (tile) from the image as a PyTorch Tensor.
        """
        with rasterio.open(self.filepath) as src:
            window = Window(col_off, row_off, width, height)
            data = src.read(window=window)
            return torch.from_numpy(data)
