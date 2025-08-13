"""Model registry client implementation."""

import hashlib
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import httpx
from loguru import logger

from freshlens.config import get_config
from freshlens.data.exceptions import (
    DownloadError,
    RegistryError,
    UploadError,
    VersionNotFoundError,
)
from freshlens.data.models import ModelMetadata
from freshlens.interfaces.model_registry import IModelRegistry


class ModelRegistryClient(IModelRegistry):
    """Client for model registry operations."""

    def __init__(self) -> None:
        """Initialize model registry client."""
        self.config = get_config()
        self.registry_uri = self.config.registry_uri
        self.is_local = self.registry_uri.startswith("file://")
        
        if self.is_local:
            self.base_path = Path(self.registry_uri.replace("file://", ""))
            self.base_path.mkdir(parents=True, exist_ok=True)
        else:
            self.session = httpx.Client(timeout=30.0, verify=self.config.verify_ssl)
        
        logger.info(f"Model registry initialized: {self.registry_uri}")

    def get_latest_model(self) -> tuple[str, ModelMetadata]:
        """Get information about the latest available model."""
        try:
            if self.is_local:
                return self._get_latest_local()
            else:
                return self._get_latest_remote()
        except Exception as e:
            logger.error(f"Failed to get latest model: {e}")
            raise RegistryError(f"Failed to get latest model: {e}") from e

    def _get_latest_local(self) -> tuple[str, ModelMetadata]:
        """Get latest model from local filesystem."""
        versions_file = self.base_path / "versions.json"
        if not versions_file.exists():
            raise RegistryError("No versions file found in registry")
        
        with open(versions_file) as f:
            versions_data = json.load(f)
        
        if not versions_data.get("versions"):
            raise RegistryError("No model versions available")
        
        # Get latest version (assuming sorted by version)
        latest_version = versions_data["versions"][-1]
        metadata_file = self.base_path / f"{latest_version}_metadata.json"
        
        if not metadata_file.exists():
            raise RegistryError(f"Metadata not found for version {latest_version}")
        
        with open(metadata_file) as f:
            metadata_dict = json.load(f)
        
        metadata = ModelMetadata.from_dict(metadata_dict)
        model_path = str(self.base_path / f"{latest_version}.onnx")
        
        return model_path, metadata

    def _get_latest_remote(self) -> tuple[str, ModelMetadata]:
        """Get latest model from remote registry."""
        response = self.session.get(f"{self.registry_uri}/models/latest")
        if response.status_code != 200:
            raise RegistryError(f"Failed to get latest model info: {response.status_code}")
        
        data = response.json()
        metadata = ModelMetadata.from_dict(data["metadata"])
        download_url = data["download_url"]
        
        return download_url, metadata

    def download_model(self, version: str, target_path: str) -> None:
        """Download specific model version to target path."""
        try:
            if self.is_local:
                self._download_local(version, target_path)
            else:
                self._download_remote(version, target_path)
        except Exception as e:
            logger.error(f"Failed to download model {version}: {e}")
            raise DownloadError(f"Failed to download model {version}: {e}") from e

    def _download_local(self, version: str, target_path: str) -> None:
        """Copy model from local registry."""
        source_path = self.base_path / f"{version}.onnx"
        if not source_path.exists():
            raise VersionNotFoundError(f"Model version {version} not found")
        
        target = Path(target_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        
        # Copy file
        import shutil
        shutil.copy2(source_path, target)
        
        logger.info(f"Model {version} copied to {target_path}")

    def _download_remote(self, version: str, target_path: str) -> None:
        """Download model from remote registry."""
        response = self.session.get(f"{self.registry_uri}/models/{version}")
        if response.status_code == 404:
            raise VersionNotFoundError(f"Model version {version} not found")
        elif response.status_code != 200:
            raise DownloadError(f"Download failed: {response.status_code}")
        
        target = Path(target_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        
        with open(target, "wb") as f:
            f.write(response.content)
        
        logger.info(f"Model {version} downloaded to {target_path}")

    def upload_model(self, model_path: str, metadata: ModelMetadata) -> str:
        """Upload model to registry (for aggregator use)."""
        try:
            if self.is_local:
                return self._upload_local(model_path, metadata)
            else:
                return self._upload_remote(model_path, metadata)
        except Exception as e:
            logger.error(f"Failed to upload model: {e}")
            raise UploadError(f"Failed to upload model: {e}") from e

    def _upload_local(self, model_path: str, metadata: ModelMetadata) -> str:
        """Upload model to local registry."""
        source = Path(model_path)
        if not source.exists():
            raise FileNotFoundError(f"Model file not found: {model_path}")
        
        version = metadata.version
        target_model = self.base_path / f"{version}.onnx"
        target_metadata = self.base_path / f"{version}_metadata.json"
        
        # Copy model file
        import shutil
        shutil.copy2(source, target_model)
        
        # Save metadata
        with open(target_metadata, "w") as f:
            json.dump(metadata.to_dict(), f, indent=2)
        
        # Update versions list
        self._update_versions_list(version)
        
        logger.info(f"Model {version} uploaded to local registry")
        return version

    def _upload_remote(self, model_path: str, metadata: ModelMetadata) -> str:
        """Upload model to remote registry."""
        with open(model_path, "rb") as f:
            files = {"model": f}
            data = {"metadata": json.dumps(metadata.to_dict())}
            
            response = self.session.post(
                f"{self.registry_uri}/models",
                files=files,
                data=data
            )
        
        if response.status_code != 201:
            raise UploadError(f"Upload failed: {response.status_code}")
        
        result = response.json()
        version = result["version"]
        
        logger.info(f"Model {version} uploaded to remote registry")
        return version

    def _update_versions_list(self, version: str) -> None:
        """Update local versions list."""
        versions_file = self.base_path / "versions.json"
        
        if versions_file.exists():
            with open(versions_file) as f:
                versions_data = json.load(f)
        else:
            versions_data = {"versions": []}
        
        if version not in versions_data["versions"]:
            versions_data["versions"].append(version)
            versions_data["versions"].sort()
        
        with open(versions_file, "w") as f:
            json.dump(versions_data, f, indent=2)

    def list_versions(self) -> list[str]:
        """List all available model versions."""
        try:
            if self.is_local:
                return self._list_versions_local()
            else:
                return self._list_versions_remote()
        except Exception as e:
            logger.error(f"Failed to list versions: {e}")
            raise RegistryError(f"Failed to list versions: {e}") from e

    def _list_versions_local(self) -> list[str]:
        """List versions from local registry."""
        versions_file = self.base_path / "versions.json"
        if not versions_file.exists():
            return []
        
        with open(versions_file) as f:
            versions_data = json.load(f)
        
        return versions_data.get("versions", [])

    def _list_versions_remote(self) -> list[str]:
        """List versions from remote registry."""
        response = self.session.get(f"{self.registry_uri}/models")
        if response.status_code != 200:
            raise RegistryError(f"Failed to list versions: {response.status_code}")
        
        data = response.json()
        return data.get("versions", [])

    def __del__(self) -> None:
        """Cleanup HTTP session."""
        if hasattr(self, "session"):
            self.session.close()