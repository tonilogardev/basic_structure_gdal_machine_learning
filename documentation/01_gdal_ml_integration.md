# GDAL & Machine Learning Integration

## Objetivo
Este proyecto base (Boilerplate) resuelve el conflicto histórico de dependencias (ABI Hell) entre **GDAL** (Rasterio, C++) y **Machine Learning** (PyTorch, CUDA). Garantiza que ambos puedan coexistir y procesar datos masivos en memoria sin errores de `segmentation fault` ni pérdida de metadatos espaciales (EPSG).

## Arquitectura de la Solución

> **Rama actual: `structure_basic_project_miniforge_without_docker`**
> Esta rama utiliza exclusivamente **Miniforge/Conda** como entorno de ejecución.
> Para la versión basada en Docker, consulta la rama `structure_basic_project_docker`.

1.  **Aislamiento Conda**: Entorno virtual gestionado por Miniforge con canal `conda-forge` y prioridad estricta.
2.  **Paquetes Precompilados**: Instalación de `rasterio`, `torch`, `torchgeo` y `geopandas` como binarios precompilados de `conda-forge`, evitando compilación manual de GDAL.
3.  **Coexistencia Verificada**: PyTorch 2.10.0 (CUDA) + GDAL 3.12.2 + Rasterio 1.4.4 validados sin conflictos de DLL (`libiomp5md.dll`, OpenMP).

---

## Requisitos de Instalación

### 1. Instalar Miniforge3

Descargar desde: https://github.com/conda-forge/miniforge/releases/latest

```powershell
# Instalación silenciosa (solo usuario actual, sin admin)
Start-Process -FilePath "Miniforge3-Windows-x86_64.exe" `
  -ArgumentList "/InstallationType=JustMe", "/RegisterPython=0", "/AddToPath=0", "/S", `
  "/D=$env:USERPROFILE\Miniforge3" -Wait
```

### 2. Crear entorno con todas las dependencias

```powershell
# Configurar conda-forge con prioridad estricta
conda config --add channels conda-forge
conda config --set channel_priority strict

# Crear entorno (un solo comando para resolver dependencias conjuntamente)
conda create -n geo_ml python=3.11 pytorch torchvision torchgeo rasterio geopandas typer -y
```

> **Nota**: `torchaudio` no está disponible en `conda-forge` para Windows (`win-64`), pero no es una dependencia requerida por este proyecto.

### Versiones validadas

| Paquete     | Versión  | Canal        |
|-------------|----------|--------------|
| Python      | 3.11.15  | conda-forge  |
| PyTorch     | 2.10.0   | conda-forge  |
| GDAL        | 3.12.2   | conda-forge  |
| Rasterio    | 1.4.4    | conda-forge  |
| GeoPandas   | 1.1.2    | conda-forge  |
| TorchGeo    | 0.8.1    | conda-forge  |
| Typer       | ✓        | conda-forge  |

---

## Cómo Comprobar la Integración

Si acabas de clonar este repositorio y quieres asegurarte de que tu entorno está listo y es inmune a los conflictos mencionados, ejecuta la tubería de validación (End-to-End).

### Paso 1: Levantar y Validar

```powershell
# Configurar entorno
$condaEnv = "$env:USERPROFILE\Miniforge3\envs\geo_ml"
$env:Path = "$condaEnv;$condaEnv\Library\bin;$condaEnv\Scripts;" + $env:Path
$env:GDAL_DATA = "$condaEnv\Library\share\gdal"
$env:PROJ_DATA = "$condaEnv\Library\share\proj"
$env:PYTHONPATH = "<ruta_al_proyecto>"

# Ejecutar validación
& "$condaEnv\python.exe" src/main.py validate-pipeline
```

### Paso 2: Entender qué ha ocurrido
El comando `validate-pipeline` hace lo siguiente:
1.  **[GDAL]**: Genera una imagen `.tif` (Raster) sintética de gran tamaño llamada `dummy_input.tif`.
2.  **[GDAL]**: Lee este archivo mediante "Lectura en Ventanas" (*Windowed Reading*) cargando solo un parche de 512x512 para no ahogar la RAM.
3.  **[PyTorch]**: Transforma ese cuadrante en un Tensor e inyecta la carga en un modelo neuronal (*DummyModel*) residente en memoria.
4.  **[GDAL]**: Escribe el resultado como `dummy_output.tif`, pero obligando a que se inyecte exactamente el mismo mapeo espacial y el código EPSG original (CRS).

### Paso 3: Verificar Resultados (Éxito)
Si el Boilerplate funciona en tu máquina, deberías ver esto por consola sin ningún error:

```text
1. Generating synthetic GeoTIFF (EPSG:4326)...
2. Reading a 512x512 window via SatelliteImageHandler...
3. Running PyTorch Inference Engine on Tensor of shape torch.Size([1, 512, 512])...
4. Writing result back to GeoTIFF preserving CRS...
Success! Output written to data/dummy_output.tif. Pipeline is robust.
```

¡Ya puedes empezar a construir tu lógica real en `src/models` y `src/data` con total tranquilidad!
