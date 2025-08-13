"""Core interfaces for FreshLens system components."""

from freshlens.interfaces.inference import IInferenceService
from freshlens.interfaces.explainability import IExplainabilityService
from freshlens.interfaces.fl_client import IFLClient
from freshlens.interfaces.model_registry import IModelRegistry
from freshlens.interfaces.providers import ITipsProvider, ICO2Provider

__all__ = [
    "IInferenceService",
    "IExplainabilityService", 
    "IFLClient",
    "IModelRegistry",
    "ITipsProvider",
    "ICO2Provider",
]