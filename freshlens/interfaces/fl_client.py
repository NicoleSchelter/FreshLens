"""Interface for federated learning clients."""

from abc import abstractmethod
from typing import Any, Protocol

from freshlens.data.models import FeedbackSample, ModelDelta, ModelArtifact


class IFLClient(Protocol):
    """Interface for federated learning client operations."""

    @abstractmethod
    def train_local(self, feedback_data: list[FeedbackSample]) -> ModelDelta:
        """
        Perform local training with feedback data.
        
        Args:
            feedback_data: List of feedback samples for training
            
        Returns:
            ModelDelta containing weight updates and metadata
            
        Raises:
            TrainingError: If local training fails
            InsufficientDataError: If not enough feedback data
        """
        ...

    @abstractmethod
    def send_update(self, delta: ModelDelta, round_id: int, metrics: dict[str, Any]) -> None:
        """
        Send model update to federated learning aggregator.
        
        Args:
            delta: Model weight updates
            round_id: Current FL round identifier
            metrics: Training metrics to send with update
            
        Raises:
            NetworkError: If communication with aggregator fails
            AuthenticationError: If client authentication fails
        """
        ...

    @abstractmethod
    def pull_global_model(self) -> ModelArtifact | None:
        """
        Pull latest global model from aggregator.
        
        Returns:
            ModelArtifact if new model available, None otherwise
            
        Raises:
            NetworkError: If communication with aggregator fails
        """
        ...

    @abstractmethod
    def is_connected(self) -> bool:
        """Check if client is connected to FL aggregator."""
        ...

    @abstractmethod
    def get_client_id(self) -> str:
        """Get unique client identifier."""
        ...