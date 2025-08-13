"""Configuration management for FreshLens."""

import os
from pathlib import Path
from typing import Any

from pydantic import BaseSettings, Field


class FreshLensConfig(BaseSettings):
    """FreshLens configuration settings."""
    
    # Application settings
    app_name: str = "FreshLens"
    version: str = "0.1.0"
    debug: bool = Field(default=False, env="DEBUG")
    
    # Model settings
    model_path: str = Field(default="models/food_classifier.onnx", env="MODEL_PATH")
    model_input_size: tuple[int, int] = (224, 224)
    model_classes: int = 3
    max_inference_time_ms: int = Field(default=3000, env="MAX_INFER_MS")
    
    # Federated Learning settings
    fl_enabled: bool = Field(default=True, env="FL_ENABLED")
    fl_endpoint: str = Field(default="http://localhost:8080", env="FL_ENDPOINT")
    fl_token: str = Field(default="dev-token", env="FL_TOKEN")
    fl_client_id: str = Field(default="", env="FL_CLIENT_ID")
    
    # Model Registry settings
    registry_uri: str = Field(default="file://./models", env="REGISTRY_URI")
    registry_check_interval: int = Field(default=300, env="REGISTRY_CHECK_INTERVAL")
    
    # Feature flags
    heatmap_enabled: bool = Field(default=True, env="HEATMAP_ENABLED")
    quantize_int8: bool = Field(default=True, env="QUANTIZE_INT8")
    offline_only: bool = Field(default=False, env="OFFLINE_ONLY")
    
    # Performance settings
    batch_size: int = Field(default=8, env="BATCH_SIZE")
    num_workers: int = Field(default=2, env="NUM_WORKERS")
    
    # Storage settings
    cache_dir: str = Field(default=".freshlens", env="CACHE_DIR")
    max_cache_size_mb: int = Field(default=500, env="MAX_CACHE_SIZE_MB")
    
    # Security settings
    tls_cert_path: str = Field(default="", env="TLS_CERT_PATH")
    verify_ssl: bool = Field(default=True, env="VERIFY_SSL")
    
    # Logging settings
    log_level: str = Field(default="INFO", env="LOG_LEVEL")
    log_file: str = Field(default="", env="LOG_FILE")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

    def get_cache_dir(self) -> Path:
        """Get cache directory path."""
        cache_path = Path.home() / self.cache_dir
        cache_path.mkdir(exist_ok=True)
        return cache_path

    def get_model_cache_dir(self) -> Path:
        """Get model cache directory path."""
        model_cache = self.get_cache_dir() / "models"
        model_cache.mkdir(exist_ok=True)
        return model_cache

    def get_settings_dir(self) -> Path:
        """Get settings directory path."""
        settings_dir = self.get_cache_dir() / "settings"
        settings_dir.mkdir(exist_ok=True)
        return settings_dir

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary."""
        return self.dict()


# Global configuration instance
config = FreshLensConfig()


def get_config() -> FreshLensConfig:
    """Get global configuration instance."""
    return config


def update_config(**kwargs: Any) -> None:
    """Update configuration with new values."""
    global config
    for key, value in kwargs.items():
        if hasattr(config, key):
            setattr(config, key, value)