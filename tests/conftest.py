"""Pytest configuration and fixtures."""

import tempfile
from pathlib import Path
from typing import Generator

import numpy as np
import pytest
from PIL import Image

from freshlens.config import FreshLensConfig
from freshlens.data.models import FoodClass, PredictionResult


@pytest.fixture
def temp_dir() -> Generator[Path, None, None]:
    """Create temporary directory for tests."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield Path(tmp_dir)


@pytest.fixture
def test_config(temp_dir: Path) -> FreshLensConfig:
    """Create test configuration."""
    config = FreshLensConfig(
        cache_dir=str(temp_dir / ".freshlens"),
        model_path=str(temp_dir / "test_model.onnx"),
        fl_enabled=False,
        offline_only=True,
        debug=True,
    )
    return config


@pytest.fixture
def sample_image() -> np.ndarray:
    """Create sample image for testing."""
    # Create a simple 224x224x3 RGB image
    image = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
    return image


@pytest.fixture
def sample_image_pil(sample_image: np.ndarray) -> Image.Image:
    """Create sample PIL image for testing."""
    return Image.fromarray(sample_image)


@pytest.fixture
def sample_prediction() -> PredictionResult:
    """Create sample prediction result."""
    from datetime import datetime
    
    return PredictionResult(
        label=FoodClass.FRESH,
        confidence=0.85,
        processing_time_ms=150,
        model_version="test_v1",
        timestamp=datetime.now(),
        raw_probabilities=np.array([0.85, 0.10, 0.05]),
    )


@pytest.fixture
def mock_model_file(temp_dir: Path) -> Path:
    """Create mock ONNX model file."""
    model_file = temp_dir / "mock_model.onnx"
    
    # Create a minimal mock ONNX file (just empty bytes for testing)
    model_file.write_bytes(b"mock_onnx_model_data")
    
    return model_file