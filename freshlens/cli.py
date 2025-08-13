"""Command line interface for FreshLens."""

import asyncio
from pathlib import Path
from typing import Optional

import typer
from loguru import logger

from freshlens.config import get_config, update_config
from freshlens.data.cache import ModelCache
from freshlens.services.model_registry_client import ModelRegistryClient
from freshlens.services.onnx_inference import ONNXInferenceService

app = typer.Typer(
    name="freshlens",
    help="FreshLens - Federated Food Freshness Detection",
    add_completion=False,
)


@app.command()
def run(
    host: str = typer.Option("localhost", help="Host to bind to"),
    port: int = typer.Option(8501, help="Port to bind to"),
    debug: bool = typer.Option(False, help="Enable debug mode"),
) -> None:
    """Run the FreshLens Streamlit application."""
    import streamlit.web.cli as stcli
    import sys
    
    # Update config
    update_config(debug=debug)
    
    # Prepare streamlit arguments
    sys.argv = [
        "streamlit",
        "run",
        str(Path(__file__).parent / "ui" / "app.py"),
        "--server.address", host,
        "--server.port", str(port),
        "--server.headless", "true",
        "--browser.gatherUsageStats", "false",
    ]
    
    if debug:
        sys.argv.extend(["--logger.level", "debug"])
    
    logger.info(f"Starting FreshLens UI on {host}:{port}")
    stcli.main()


@app.command()
def predict(
    image_path: str = typer.Argument(..., help="Path to image file"),
    model_path: Optional[str] = typer.Option(None, help="Path to ONNX model"),
    show_heatmap: bool = typer.Option(False, help="Generate explanation heatmap"),
) -> None:
    """Predict food freshness from command line."""
    from PIL import Image
    import numpy as np
    
    config = get_config()
    
    # Load image
    try:
        image = Image.open(image_path)
        logger.info(f"Loaded image: {image_path}")
    except Exception as e:
        typer.echo(f"Error loading image: {e}", err=True)
        raise typer.Exit(1)
    
    # Initialize inference service
    inference_service = ONNXInferenceService()
    
    # Load model
    if model_path:
        model_file = model_path
    else:
        model_cache = ModelCache()
        model_file = model_cache.get_current_model_path()
        if not model_file:
            typer.echo("No model found. Please specify --model-path or ensure model is cached.", err=True)
            raise typer.Exit(1)
    
    try:
        inference_service.load_model(model_file)
        logger.info(f"Loaded model: {model_file}")
    except Exception as e:
        typer.echo(f"Error loading model: {e}", err=True)
        raise typer.Exit(1)
    
    # Preprocess image
    from freshlens.logic.preprocessing import ImagePreprocessor
    
    preprocessor = ImagePreprocessor()
    try:
        processed_image = preprocessor.preprocess(np.array(image))
        logger.info("Image preprocessed successfully")
    except Exception as e:
        typer.echo(f"Error preprocessing image: {e}", err=True)
        raise typer.Exit(1)
    
    # Run inference
    try:
        prediction = inference_service.predict(processed_image)
        
        # Display results
        typer.echo(f"\n🎯 Prediction Results:")
        typer.echo(f"Label: {prediction.label.value}")
        typer.echo(f"Confidence: {prediction.confidence:.3f}")
        typer.echo(f"Processing Time: {prediction.processing_time_ms}ms")
        typer.echo(f"Model Version: {prediction.model_version}")
        
        # Generate heatmap if requested
        if show_heatmap:
            try:
                from freshlens.services.gradcam_explainer import GradCAMExplainer
                
                explainer = GradCAMExplainer()
                if explainer.is_available():
                    heatmap = explainer.generate_heatmap(
                        processed_image, 
                        prediction.label.value
                    )
                    
                    # Save heatmap
                    heatmap_path = Path(image_path).with_suffix(".heatmap.png")
                    heatmap_display = (heatmap * 255).astype(np.uint8)
                    Image.fromarray(heatmap_display).save(heatmap_path)
                    typer.echo(f"Heatmap saved: {heatmap_path}")
                else:
                    typer.echo("Heatmap generation not available", err=True)
                    
            except Exception as e:
                typer.echo(f"Heatmap generation failed: {e}", err=True)
        
    except Exception as e:
        typer.echo(f"Prediction failed: {e}", err=True)
        raise typer.Exit(1)


@app.command()
def download_model(
    version: Optional[str] = typer.Option(None, help="Model version to download"),
    output_path: Optional[str] = typer.Option(None, help="Output path for model"),
) -> None:
    """Download model from registry."""
    config = get_config()
    registry = ModelRegistryClient()
    model_cache = ModelCache()
    
    try:
        if version:
            # Download specific version
            if not output_path:
                output_path = str(model_cache.cache_dir / f"model_{version}.onnx")
            
            registry.download_model(version, output_path)
            typer.echo(f"Downloaded model {version} to {output_path}")
        else:
            # Download latest model
            model_url, metadata = registry.get_latest_model()
            
            if not output_path:
                output_path = str(model_cache.cache_dir / f"model_{metadata.version}.onnx")
            
            if model_url.startswith("file://") or model_url.startswith("/"):
                # Local file
                import shutil
                shutil.copy2(model_url.replace("file://", ""), output_path)
            else:
                # Remote download
                registry.download_model(metadata.version, output_path)
            
            # Cache the model
            model_cache.store_model(output_path, metadata.version, metadata.to_dict())
            
            typer.echo(f"Downloaded latest model {metadata.version} to {output_path}")
            typer.echo(f"Accuracy: {metadata.accuracy:.3f}")
            typer.echo(f"Size: {metadata.model_size_mb:.1f} MB")
            
    except Exception as e:
        typer.echo(f"Download failed: {e}", err=True)
        raise typer.Exit(1)


@app.command()
def list_models() -> None:
    """List available models in registry."""
    registry = ModelRegistryClient()
    
    try:
        versions = registry.list_versions()
        
        if not versions:
            typer.echo("No models available in registry")
            return
        
        typer.echo("Available models:")
        for version in versions:
            typer.echo(f"  - {version}")
            
    except Exception as e:
        typer.echo(f"Failed to list models: {e}", err=True)
        raise typer.Exit(1)


@app.command()
def status() -> None:
    """Show FreshLens system status."""
    config = get_config()
    model_cache = ModelCache()
    
    typer.echo("🥬 FreshLens System Status\n")
    
    # Configuration
    typer.echo("Configuration:")
    typer.echo(f"  Version: {config.version}")
    typer.echo(f"  Debug: {config.debug}")
    typer.echo(f"  FL Enabled: {config.fl_enabled}")
    typer.echo(f"  Offline Only: {config.offline_only}")
    typer.echo(f"  Cache Dir: {config.get_cache_dir()}")
    
    # Model status
    typer.echo("\nModel Status:")
    model_path = model_cache.get_current_model_path()
    if model_path:
        typer.echo(f"  Current Model: {model_path}")
        
        metadata = model_cache.get_model_metadata()
        if metadata:
            typer.echo(f"  Version: {metadata.get('version', 'unknown')}")
            typer.echo(f"  Size: {metadata.get('file_size', 0) / (1024*1024):.1f} MB")
        
        integrity_ok = model_cache.verify_model_integrity()
        typer.echo(f"  Integrity: {'✅ OK' if integrity_ok else '❌ Failed'}")
    else:
        typer.echo("  No model loaded")
    
    # Test inference service
    typer.echo("\nInference Service:")
    try:
        inference_service = ONNXInferenceService()
        if model_path:
            inference_service.load_model(model_path)
            typer.echo("  Status: ✅ Ready")
            
            model_info = inference_service.get_model_info()
            typer.echo(f"  Providers: {model_info.get('providers', 'unknown')}")
        else:
            typer.echo("  Status: ❌ No model")
    except Exception as e:
        typer.echo(f"  Status: ❌ Error - {e}")


@app.command()
def demo() -> None:
    """Run demo simulation with multiple clients."""
    typer.echo("🎬 Starting FreshLens Demo Simulation")
    typer.echo("This will simulate multiple FL clients for demonstration.")
    
    # This would implement the demo simulation
    # For now, just show what it would do
    typer.echo("\nDemo simulation would:")
    typer.echo("1. Start FL aggregator service")
    typer.echo("2. Launch multiple simulated clients")
    typer.echo("3. Generate synthetic feedback data")
    typer.echo("4. Run federated learning rounds")
    typer.echo("5. Display real-time metrics")
    
    typer.echo("\n💡 To run the full demo, use Docker Compose:")
    typer.echo("   docker-compose up --scale client=5")


def main() -> None:
    """Main CLI entry point."""
    app()


if __name__ == "__main__":
    main()