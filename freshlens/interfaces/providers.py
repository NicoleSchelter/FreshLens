"""Interfaces for optional service providers."""

from abc import abstractmethod
from typing import Protocol

from freshlens.data.models import FoodClass


class ITipsProvider(Protocol):
    """Interface for food storage tips and recipes provider."""

    @abstractmethod
    def get_tips(self, food_class: FoodClass, freshness_state: str) -> list[str]:
        """
        Get storage tips and recipes for food item.
        
        Args:
            food_class: Type of food item
            freshness_state: Current freshness state (fresh/borderline/spoiled)
            
        Returns:
            List of tips and recipe suggestions
        """
        ...


class ICO2Provider(Protocol):
    """Interface for CO2 impact estimation provider."""

    @abstractmethod
    def estimate_co2_savings(self, food_class: FoodClass, quantity: float = 1.0) -> dict[str, float]:
        """
        Estimate CO2 savings from preventing food waste.
        
        Args:
            food_class: Type of food item
            quantity: Estimated quantity (default 1.0 unit)
            
        Returns:
            Dictionary with CO2 savings metrics
        """
        ...