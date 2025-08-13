"""Local providers for tips and CO2 estimation."""

from typing import Any

from freshlens.data.models import FoodClass
from freshlens.interfaces.providers import ICO2Provider, ITipsProvider


class LocalTipsProvider(ITipsProvider):
    """Local tips provider with static lookup tables."""

    def __init__(self) -> None:
        """Initialize local tips provider."""
        self.tips_database = {
            FoodClass.FRESH: {
                "general": [
                    "Store in a cool, dry place",
                    "Keep away from direct sunlight",
                    "Use within recommended timeframe",
                    "Check regularly for signs of spoilage",
                ]
            },
            FoodClass.BORDERLINE: {
                "general": [
                    "Use immediately or within 24 hours",
                    "Cook thoroughly before consuming",
                    "Consider using in cooked dishes",
                    "Perfect for smoothies or baking",
                    "Can be frozen for later use",
                ],
                "recipes": [
                    "Make a smoothie with overripe fruits",
                    "Use in baking (banana bread, apple pie)",
                    "Create a stir-fry with slightly wilted vegetables",
                    "Make soup or stock from aging vegetables",
                ]
            },
            FoodClass.SPOILED: {
                "general": [
                    "Do not consume - discard safely",
                    "Compost if possible to reduce waste",
                    "Clean storage area to prevent contamination",
                    "Review storage practices to prevent future waste",
                ]
            }
        }

    def get_tips(self, food_class: FoodClass, freshness_state: str) -> list[str]:
        """Get storage tips and recipes for food item."""
        try:
            # Convert string to enum if needed
            if isinstance(freshness_state, str):
                state = FoodClass(freshness_state)
            else:
                state = freshness_state

            tips = []
            
            # Get general tips
            if state in self.tips_database:
                tips.extend(self.tips_database[state].get("general", []))
                
                # Add recipes for borderline items
                if state == FoodClass.BORDERLINE:
                    tips.extend(self.tips_database[state].get("recipes", []))
            
            return tips
            
        except (ValueError, KeyError):
            return ["No specific tips available for this item."]


class LocalCO2Provider(ICO2Provider):
    """Local CO2 estimation provider with static calculations."""

    def __init__(self) -> None:
        """Initialize local CO2 provider."""
        # CO2 emissions per kg of food waste (approximate values)
        self.co2_factors = {
            "fruits": 2.1,      # kg CO2 per kg food waste
            "vegetables": 1.8,   # kg CO2 per kg food waste
            "dairy": 3.2,       # kg CO2 per kg food waste
            "meat": 6.5,        # kg CO2 per kg food waste
            "grains": 1.4,      # kg CO2 per kg food waste
            "default": 2.5,     # Average across food types
        }
        
        # Average weight per food item (kg)
        self.average_weights = {
            "apple": 0.18,
            "banana": 0.12,
            "tomato": 0.15,
            "default": 0.2,
        }

    def estimate_co2_savings(self, food_class: FoodClass, quantity: float = 1.0) -> dict[str, float]:
        """Estimate CO2 savings from preventing food waste."""
        # Use default values for demo
        food_category = "default"
        item_weight = self.average_weights.get("default", 0.2)
        co2_factor = self.co2_factors.get(food_category, 2.5)
        
        # Calculate total weight and CO2 savings
        total_weight_kg = item_weight * quantity
        co2_saved_kg = total_weight_kg * co2_factor
        
        # Convert to more meaningful units
        co2_saved_g = co2_saved_kg * 1000
        
        return {
            "co2_saved_kg": round(co2_saved_kg, 3),
            "co2_saved_g": round(co2_saved_g, 1),
            "food_weight_kg": round(total_weight_kg, 3),
            "equivalent_car_km": round(co2_saved_kg / 0.12, 2),  # Assuming 120g CO2/km
            "equivalent_trees": round(co2_saved_kg / 21.77, 4),  # Trees absorb ~22kg CO2/year
        }