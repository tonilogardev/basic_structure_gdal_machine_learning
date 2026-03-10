---
description: Manage Conda environment operations for the antigravity-geo-ml project. Handles GDAL, PyTorch, and dependency management via Miniforge/conda-forge.
---

# Conda Environment Operations

## Index
1. [Environment Setup](#1-environment-setup)
2. [Running the CLI](#2-running-the-cli)
3. [Environment Variables](#3-environment-variables)
4. [Adding Dependencies](#4-adding-dependencies)

---

## 1 Environment Setup
- ***Instruction***: Use Miniforge with `conda-forge` channel and strict priority. Always install all dependencies in a single command to avoid resolution conflicts between GDAL and PyTorch.
- ***Visuals***: None
- ***File References***:
    - Verify [pyproject.toml](../../pyproject.toml)

```powershell
conda config --add channels conda-forge
conda config --set channel_priority strict
conda create -n geo_ml python=3.11 pytorch torchvision torchgeo rasterio geopandas typer -y
```
[←Index](#index)

## 2 Running the CLI
- ***Instruction***: Use `run_project.ps1` for initial setup and validation, or activate the environment manually.
- ***Visuals***: None
- ***File References***:
    - Use [run_project.ps1](../../run_project.ps1) for initial setup.

```powershell
# Option A: Use the setup script
.\run_project.ps1

# Option B: Manual activation
conda activate geo_ml
python src/main.py --help
```
[←Index](#index)

## 3 Environment Variables
- ***Instruction***: When running without `conda activate`, set these variables manually. Conda activation handles them automatically.
- ***Visuals***: None
- ***File References***: None

```powershell
$condaEnv = "$env:USERPROFILE\Miniforge3\envs\geo_ml"
$env:GDAL_DATA = "$condaEnv\Library\share\gdal"
$env:PROJ_DATA = "$condaEnv\Library\share\proj"
$env:PYTHONPATH = "<project_root>"
```
[←Index](#index)

## 4 Adding Dependencies
- ***Instruction***: Always install new packages via `conda install` from `conda-forge`. Never mix `pip` and `conda` unless the package is unavailable on conda-forge.
- ***Visuals***: None
- ***File References***: None

```powershell
conda activate geo_ml
conda install <package_name> -y
```

> **Warning**: If mixing pip and conda, always install conda packages FIRST, then pip packages. Never the reverse.

[←Index](#index)
