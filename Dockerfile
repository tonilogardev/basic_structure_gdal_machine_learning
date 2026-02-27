# STAGE 1: Builder (Compilación de GDAL y Dependencias)
FROM nvidia/cuda:12.3.1-devel-ubuntu22.04 AS builder

# Instalar dependencias de compilación
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    libgdal-dev \
    python3-dev \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

# Crear entorno virtual y preparar GDAL
RUN pip3 install --no-cache-dir --prefix=/install GDAL==$(gdal-config --version)

# STAGE 2: Runtime (Imagen Final Ligera)
FROM nvidia/cuda:12.3.1-runtime-ubuntu22.04

# Instalar solo las librerías de sistema necesarias (binarios)
RUN apt-get update && apt-get install -y \
    libgdal30 \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

# Copiar las librerías instaladas del Stage 1 (sin los compiladores)
COPY --from=builder /install /usr/local

# Configurar variables de entorno críticas
ENV GDAL_DATA=/usr/share/gdal
ENV PROJ_LIB=/usr/share/proj
ENV PYTHONUNBUFFERED=1

# Instalar el stack de Deep Learning y GIS Python
# Usamos versiones específicas para evitar el "Environment Drift"
RUN pip3 install --no-cache-dir \
    torch \
    torchvision \
    torchaudio \
    rasterio \
    torchgeo \
    typer \
    geopandas

WORKDIR /app
COPY . .

# Comando por defecto (nuestro CLI)
ENTRYPOINT ["python3", "src/main.py"]
