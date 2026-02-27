import typer
from pathlib import Path

app = typer.Typer(help="Geospatial-AI CLI for satellite imagery inference.")

@app.command()
def process(
    input_file: Path = typer.Argument(..., help="Path to input GeoTIFF"),
    output_file: Path = typer.Argument(..., help="Path to output GeoTIFF"),
    model_path: str = typer.Option(..., "--model", "-m", help="Path to model weights")
):
    """
    Process a requested satellite image.
    """
    typer.echo(f"Processing {input_file} -> {output_file} with model {model_path}")

@app.command()
def train(
    dataset_path: Path = typer.Argument(..., help="Path to training dataset"),
    epochs: int = typer.Option(10, help="Number of epochs to train")
):
    """
    Train a model on a dataset.
    """
    typer.echo(f"Training on {dataset_path} for {epochs} epochs")

@app.command()
def export(
    model_path: Path = typer.Argument(..., help="Path to PyTorch model"),
    output_path: Path = typer.Argument(..., help="Path to exported ONNX model")
):
    """
    Export a PyTorch model to ONNX.
    """
    typer.echo(f"Exporting model {model_path} to {output_path}")

if __name__ == "__main__":
    app()
