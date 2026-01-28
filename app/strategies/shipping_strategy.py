"""Strategy pattern for shipping cost calculation."""
from abc import ABC, abstractmethod


class ShippingStrategy(ABC):
    """Base class for shipping strategies."""
    
    @property
    @abstractmethod
    def name(self):
        pass
    
    @property
    @abstractmethod
    def base_cost(self):
        pass
    
    @abstractmethod
    def calculate_cost(self, distance_km, weight_kg, rate_per_km_per_kg):
        pass
    
    def get_breakdown(self, distance_km, weight_kg, rate_per_km_per_kg):
        return {
            "strategy": self.name,
            "base_cost": self.base_cost,
            "total_cost": self.calculate_cost(distance_km, weight_kg, rate_per_km_per_kg)
        }


class StandardShippingStrategy(ShippingStrategy):
    """Standard delivery: Cost = 10 + (D × R × W)"""
    
    @property
    def name(self):
        return "standard"
    
    @property
    def base_cost(self):
        return 10.0
    
    def calculate_cost(self, distance_km, weight_kg, rate_per_km_per_kg):
        return round(self.base_cost + (distance_km * rate_per_km_per_kg * weight_kg), 2)


class ExpressShippingStrategy(ShippingStrategy):
    """Express delivery: Cost = 10 + (1.2 × W) + (D × R × W)"""
    
    WEIGHT_MULTIPLIER = 1.2
    
    @property
    def name(self):
        return "express"
    
    @property
    def base_cost(self):
        return 10.0
    
    def calculate_cost(self, distance_km, weight_kg, rate_per_km_per_kg):
        weight_surcharge = self.WEIGHT_MULTIPLIER * weight_kg
        distance_cost = distance_km * rate_per_km_per_kg * weight_kg
        return round(self.base_cost + weight_surcharge + distance_cost, 2)


class SameDayShippingStrategy(ShippingStrategy):
    """Same-day delivery with premium pricing."""
    
    WEIGHT_MULTIPLIER = 2.0
    DISTANCE_MULTIPLIER = 1.5
    
    @property
    def name(self):
        return "same_day"
    
    @property
    def base_cost(self):
        return 50.0
    
    def calculate_cost(self, distance_km, weight_kg, rate_per_km_per_kg):
        weight_surcharge = self.WEIGHT_MULTIPLIER * weight_kg
        distance_cost = distance_km * rate_per_km_per_kg * weight_kg * self.DISTANCE_MULTIPLIER
        return round(self.base_cost + weight_surcharge + distance_cost, 2)


class ShippingStrategyFactory:
    """Factory for creating shipping strategies."""
    
    _strategies = {
        "standard": StandardShippingStrategy(),
        "express": ExpressShippingStrategy(),
        "same_day": SameDayShippingStrategy(),
    }
    
    @classmethod
    def get_strategy(cls, delivery_speed):
        strategy = cls._strategies.get(delivery_speed.lower())
        if not strategy:
            raise ValueError(f"Unsupported delivery speed: '{delivery_speed}'")
        return strategy
    
    @classmethod
    def get_available_strategies(cls):
        return list(cls._strategies.keys())
