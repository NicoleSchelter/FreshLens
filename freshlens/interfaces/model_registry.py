"""Interface for model registry operations."""

from abc import abstractmethod
from typing import Protocol

from freshlens.data.models import ModelMetadata


class IModelRegistry(Protocol):
    """Interface for model registry client operations."""

    @abstractmethod
    def get_latest_model(self) -> tuple[str, ModelMetadata]:
        """
        Get information about the latest available model.
        
        Returns:
            Tuple of (download_url, metadata)
            
        Raises:
            RegistryError: If registry is unavailable
            ModelNotFoundError: If no models are available
        """
        ...

    @abstractmethod
    def download_model(self, version: str, target_path: str) -> None:
        """
        Download specific model version to target path.
        
        Args:
            version: Model version to download
            target_path: Local path to save model
            
        Raises:
            DownloadError: If download fails
            VersionNotFoundError: If version doesn't exist
        """
        ...

    @abstractmethod
    def upload_model(self, model_path: str, metadata: ModelMetadata) -> str:
        """
        Upload model to registry (for aggregator use).
        
        Args:
            model_path: Path to model file
            metadata: Model metadata
            
        Returns:
            Version identifier of uploaded model
            
        Raises:
            UploadError: If upload fails
        """
        ...

    @abstractmethod
    def list_versions(self) -> list[str]:
        """
        List all available model versions.
        
        Returns:
            List of version identifiers
            
        Raises:
            RegistryError: If registry is unavailable
        """
        ...