---
description: Manage Docker operations securely and efficiently, specifically handling CUDA, GDAL, and volume mounting for the antigravity-geo-ml project.
---

# Docker Operations Strategy

## Index
1. [Build Process](#1-build-process)
2. [Running the Container](#2-running-the-container)
3. [Environment Variables](#3-environment-variables)

---

## 1 Build Process
- ***Instruction***: Always use BuildKit to optimize caching for the multi-stage build.
- ***Visuals***: None
- ***File References***: 
    - Verify [Dockerfile](../Dockerfile)

```bash
DOCKER_BUILDKIT=1 docker build -t antigravity-geo-ml .
```
[←Index](#index)

## 2 Running the Container
- ***Instruction***: Always pass the `--gpus all` flag for PyTorch, and mount the `data/` and `models/` directories.
- ***Visuals***: None
- ***File References***: None

```bash
docker run --rm -it \
    --gpus all \
    -v $(pwd)/data:/app/data \
    -v $(pwd)/models:/app/models \
    antigravity-geo-ml --help
```
[←Index](#index)

## 3 Environment Variables
- ***Instruction***: Do NOT override `GDAL_DATA` or `PROJ_LIB` unless absolutely necessary, as they are hardcoded in the Dockerfile for the C++ bindings.
- ***Visuals***: None
- ***File References***: None

[←Index](#index)
