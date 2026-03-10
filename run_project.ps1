#!/usr/bin/env pwsh

# Exit immediately if a command exits with a non-zero status
$ErrorActionPreference = "Stop"

Write-Host "============================================="
Write-Host "   Starting antigravity-geo-ml Environment   "
Write-Host "   (Miniforge/Conda - Sin Docker)            "
Write-Host "============================================="

# Ensure script is run from project root
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ProjectRoot

# Configure conda environment paths
$CondaEnv = "$env:USERPROFILE\Miniforge3\envs\geo_ml"

if (-not (Test-Path $CondaEnv)) {
    Write-Host "-> Conda environment 'geo_ml' not found. Creating..."
    & "$env:USERPROFILE\Miniforge3\condabin\conda.bat" create -n geo_ml python=3.11 pytorch torchvision torchgeo rasterio geopandas typer -y
} else {
    Write-Host "-> Conda environment 'geo_ml' found."
}

# Set environment variables
$env:Path = "$CondaEnv;$CondaEnv\Library\bin;$CondaEnv\Scripts;" + $env:Path
$env:GDAL_DATA = "$CondaEnv\Library\share\gdal"
$env:PROJ_DATA = "$CondaEnv\Library\share\proj"
$env:PYTHONPATH = $ProjectRoot

# Run the default CLI command (validate-pipeline) to verify setup
Write-Host "-> Running initial CLI verification..."
& "$CondaEnv\python.exe" src/main.py validate-pipeline

Write-Host "============================================="
Write-Host "   Environment Ready!                        "
Write-Host "   Use conda activate geo_ml to work.        "
Write-Host "============================================="
