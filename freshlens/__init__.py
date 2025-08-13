"""FreshLens - Federated Food Freshness Detection System."""

__version__ = "0.1.0"
__author__ = "FreshLens Team"
__email__ = "team@freshlens.ai"

from freshlens.data.models import FoodClass, PredictionResult

__all__ = ["FoodClass", "PredictionResult", "__version__"]