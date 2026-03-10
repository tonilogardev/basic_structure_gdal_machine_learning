# Geospatial-AI CLI (antigravity-geo-ml)

## Index

1. [Project Overview](#1-project-overview)
2. [Branches](#2-branches)
3. [Quickstart](#3-quickstart)
4. [Architecture and Standards](#4-architecture-and-standards)
5. [Next steps](#5-next-steps)

---

## 1 Project Overview

- ***Instruction***: Build a robust, memory-efficient Python CLI for satellite imagery inference.
- ***Visuals***: None
- ***File References***:
    - Review internal AI blueprint [context.md](.antigravity/context.md)
    - Review GDAL & ML integration details [01_gdal_ml_integration.md](./documentation/01_gdal_ml_integration.md)

[←Index](#index)

## 2 Branches

Este repositorio ofrece dos ramas con estrategias de entorno diferentes:

| Rama | Entorno | Uso recomendado |
|------|---------|-----------------|
| `structure_basic_project_docker` | **Docker** (NVIDIA CUDA + WSL/Linux) | Producción, CI/CD, entornos con acceso a Docker |
| `structure_basic_project_miniforge_without_docker` | **Miniforge/Conda** (Windows nativo) | Entornos corporativos restringidos, sin permisos de admin |

> **Rama actual: `structure_basic_project_miniforge_without_docker`**

[←Index](#index)

## 3 Quickstart

- ***Instruction***: Ejecutar desde PowerShell en Windows. No requiere Docker, WSL ni permisos de administrador.
- ***Visuals***: None
- ***File References***:
    - Check [01_gdal_ml_integration.md](./documentation/01_gdal_ml_integration.md) for full setup instructions.

### Instalación del entorno

```powershell
# Configurar conda-forge con prioridad estricta
conda config --add channels conda-forge
conda config --set channel_priority strict

# Crear entorno con todas las dependencias
conda create -n geo_ml python=3.11 pytorch torchvision torchgeo rasterio geopandas typer -y
```

### Ejecutar la validación del pipeline

```powershell
# Configurar variables de entorno
$condaEnv = "$env:USERPROFILE\Miniforge3\envs\geo_ml"
$env:Path = "$condaEnv;$condaEnv\Library\bin;$condaEnv\Scripts;" + $env:Path
$env:GDAL_DATA = "$condaEnv\Library\share\gdal"
$env:PROJ_DATA = "$condaEnv\Library\share\proj"
$env:PYTHONPATH = "<ruta_al_proyecto>"

# Validar pipeline
& "$condaEnv\python.exe" src/main.py validate-pipeline
```

[←Index](#index)

## 4 Architecture and Standards

- ***Instruction***: Adhere strictly to the defined project architecture and workflows.
- ***Visuals***: None
- ***File References***:
    - **Models:** Configure inference in [src/models/engine.py](./src/models/engine.py). Follow standard tracking in [mlops-workflow.md](.agent/workflows/mlops-workflow.md).
    - **Data Handling:** Implement windowed CRS-aware reading in [src/data/handler.py](./src/data/handler.py). Refer to [gis-testing.md](.agent/workflows/gis-testing.md) for GeoTIFF testing rules.
    - **CLI Commands:** Add Typer commands in [src/api/cli.py](./src/api/cli.py). 

[←Index](#index)

## 5 Next steps

- [src/main.py](./src/main.py)
