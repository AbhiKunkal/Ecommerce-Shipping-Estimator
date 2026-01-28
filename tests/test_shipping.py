"""
Unit Tests for Jumbotail Shipping Estimator
Comprehensive test suite covering all business logic and edge cases.
"""
import pytest
import sys
import os

# Add app to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.utils.haversine import calculate_haversine_distance
from app.utils.weight_parser import parse_weight
from app.strategies.shipping_strategy import (
    StandardShippingStrategy,
    ExpressShippingStrategy,
    ShippingStrategyFactory
)
from app.strategies.transport_mode import TransportModeFactory
from app.cache import InMemoryCache, cached


class TestHaversineDistance:
    """Test cases for Haversine distance calculation."""
    
    def test_same_location_returns_zero(self):
        """Same coordinates should return 0 distance."""
        distance = calculate_haversine_distance(12.9716, 77.5946, 12.9716, 77.5946)
        assert distance == 0.0
    
    def test_bangalore_to_delhi(self):
        """Bangalore to Delhi should be approximately 1750 km."""
        # Bangalore: 12.9716, 77.5946
        # Delhi: 28.7041, 77.1025
        distance = calculate_haversine_distance(12.9716, 77.5946, 28.7041, 77.1025)
        assert 1700 < distance < 1800  # Allow some variation
    
    def test_bangalore_to_mumbai(self):
        """Bangalore to Mumbai should be approximately 840 km."""
        distance = calculate_haversine_distance(12.9716, 77.5946, 19.0760, 72.8777)
        assert 800 < distance < 900
    
    def test_short_distance(self):
        """Nearby locations should return small distance."""
        # Two points ~5 km apart in Bangalore
        distance = calculate_haversine_distance(12.9352, 77.6245, 12.9716, 77.5946)
        assert distance < 10
    
    def test_symmetric_distance(self):
        """Distance A->B should equal B->A."""
        d1 = calculate_haversine_distance(12.9716, 77.5946, 28.7041, 77.1025)
        d2 = calculate_haversine_distance(28.7041, 77.1025, 12.9716, 77.5946)
        assert d1 == d2


class TestWeightParser:
    """Test cases for weight string parsing."""
    
    def test_parse_kg_simple(self):
        """Parse simple kg value."""
        assert parse_weight("0.5kg") == 0.5
    
    def test_parse_kg_with_space(self):
        """Parse kg with space."""
        assert parse_weight("1.5 kg") == 1.5
    
    def test_parse_grams_to_kg(self):
        """Convert grams to kg."""
        assert parse_weight("500g") == 0.5
    
    def test_parse_grams_with_space(self):
        """Parse grams with space."""
        assert parse_weight("250 g") == 0.25
    
    def test_parse_number_only(self):
        """Number without unit defaults to kg."""
        assert parse_weight("1.5") == 1.5
    
    def test_parse_integer(self):
        """Parse integer weight."""
        assert parse_weight(1) == 1.0
    
    def test_parse_float(self):
        """Parse float weight."""
        assert parse_weight(0.75) == 0.75
    
    def test_parse_kilogram_full_word(self):
        """Parse full word 'kilogram'."""
        assert parse_weight("2kilogram") == 2.0
    
    def test_parse_gram_full_word(self):
        """Parse full word 'gram'."""
        assert parse_weight("800gram") == 0.8
    
    def test_invalid_format_raises(self):
        """Invalid format should raise ValueError."""
        with pytest.raises(ValueError):
            parse_weight("invalid")
    
    def test_negative_format_raises(self):
        """Negative weight format should raise."""
        with pytest.raises(ValueError):
            parse_weight("-5kg")


class TestTransportModeSelection:
    """Test cases for transport mode selection based on distance."""
    
    def test_mini_van_short_distance(self):
        """Distance <= 100 km should use Mini Van."""
        mode, rate = TransportModeFactory.get_mode_and_rate(50)
        assert mode == "mini_van"
        assert rate == 3.0
    
    def test_mini_van_boundary(self):
        """Exactly 100 km should use Mini Van."""
        mode, rate = TransportModeFactory.get_mode_and_rate(100)
        assert mode == "mini_van"
        assert rate == 3.0
    
    def test_truck_medium_distance(self):
        """100 < distance <= 500 km should use Truck."""
        mode, rate = TransportModeFactory.get_mode_and_rate(300)
        assert mode == "truck"
        assert rate == 2.0
    
    def test_truck_just_over_100(self):
        """Just over 100 km should use Truck."""
        mode, rate = TransportModeFactory.get_mode_and_rate(101)
        assert mode == "truck"
        assert rate == 2.0
    
    def test_truck_boundary(self):
        """Exactly 500 km should use Truck."""
        mode, rate = TransportModeFactory.get_mode_and_rate(500)
        assert mode == "truck"
        assert rate == 2.0
    
    def test_aeroplane_long_distance(self):
        """Distance > 500 km should use Aeroplane."""
        mode, rate = TransportModeFactory.get_mode_and_rate(1000)
        assert mode == "aeroplane"
        assert rate == 1.0
    
    def test_aeroplane_just_over_500(self):
        """Just over 500 km should use Aeroplane."""
        mode, rate = TransportModeFactory.get_mode_and_rate(501)
        assert mode == "aeroplane"
        assert rate == 1.0


class TestShippingCostCalculation:
    """Test cases for shipping cost formulas."""
    
    def test_standard_delivery_formula(self):
        """Standard: Cost = 10 + (D × R × W)"""
        strategy = StandardShippingStrategy()
        # Distance=100km, Weight=0.5kg, Rate=3 (mini van)
        # Cost = 10 + (100 * 3 * 0.5) = 10 + 150 = 160
        cost = strategy.calculate_cost(100, 0.5, 3.0)
        assert cost == 160.0
    
    def test_express_delivery_formula(self):
        """Express: Cost = 10 + (1.2 × W) + (D × R × W)"""
        strategy = ExpressShippingStrategy()
        # Distance=100km, Weight=0.5kg, Rate=3 (mini van)
        # Cost = 10 + (1.2 * 0.5) + (100 * 3 * 0.5) = 10 + 0.6 + 150 = 160.6
        cost = strategy.calculate_cost(100, 0.5, 3.0)
        assert cost == 160.6
    
    def test_express_more_than_standard(self):
        """Express should always cost more than Standard."""
        standard = StandardShippingStrategy()
        express = ExpressShippingStrategy()
        
        for distance in [50, 200, 1000]:
            for weight in [0.5, 1.0, 5.0]:
                for rate in [1.0, 2.0, 3.0]:
                    std_cost = standard.calculate_cost(distance, weight, rate)
                    exp_cost = express.calculate_cost(distance, weight, rate)
                    assert exp_cost > std_cost
    
    def test_cost_increases_with_distance(self):
        """Cost should increase with distance."""
        strategy = StandardShippingStrategy()
        cost_100km = strategy.calculate_cost(100, 1.0, 2.0)
        cost_200km = strategy.calculate_cost(200, 1.0, 2.0)
        assert cost_200km > cost_100km
    
    def test_cost_increases_with_weight(self):
        """Cost should increase with weight."""
        strategy = StandardShippingStrategy()
        cost_1kg = strategy.calculate_cost(100, 1.0, 2.0)
        cost_2kg = strategy.calculate_cost(100, 2.0, 2.0)
        assert cost_2kg > cost_1kg
    
    def test_strategy_factory_standard(self):
        """Factory should return StandardShippingStrategy."""
        strategy = ShippingStrategyFactory.get_strategy("standard")
        assert isinstance(strategy, StandardShippingStrategy)
    
    def test_strategy_factory_express(self):
        """Factory should return ExpressShippingStrategy."""
        strategy = ShippingStrategyFactory.get_strategy("express")
        assert isinstance(strategy, ExpressShippingStrategy)
    
    def test_strategy_factory_invalid(self):
        """Invalid strategy should raise ValueError."""
        with pytest.raises(ValueError):
            ShippingStrategyFactory.get_strategy("invalid")


class TestCache:
    """Test cases for caching functionality."""
    
    def test_set_and_get(self):
        """Test basic cache set and get."""
        cache = InMemoryCache()
        cache.set("test_key", "test_value")
        assert cache.get("test_key") == "test_value"
    
    def test_get_nonexistent(self):
        """Get nonexistent key should return None."""
        cache = InMemoryCache()
        assert cache.get("nonexistent") is None
    
    def test_delete(self):
        """Test cache delete."""
        cache = InMemoryCache()
        cache.set("test_key", "test_value")
        assert cache.delete("test_key") is True
        assert cache.get("test_key") is None
    
    def test_clear(self):
        """Test cache clear."""
        cache = InMemoryCache()
        cache.set("key1", "value1")
        cache.set("key2", "value2")
        cache.clear()
        assert cache.get("key1") is None
        assert cache.get("key2") is None
    
    def test_stats(self):
        """Test cache statistics."""
        cache = InMemoryCache()
        cache.set("key1", "value1")
        cache.get("key1")  # Hit
        cache.get("key2")  # Miss
        
        stats = cache.get_stats()
        assert stats["size"] == 1
        assert stats["hits"] == 1
        assert stats["misses"] == 1


class TestEndToEndScenarios:
    """End-to-end test scenarios combining multiple components."""
    
    def test_bangalore_to_delhi_standard_shipping(self):
        """
        Scenario: Ship 0.5kg product from Bangalore warehouse to Delhi customer.
        Distance: ~1750 km (Aeroplane, Rate=1)
        Standard: 10 + (1750 * 1 * 0.5) = 10 + 875 = 885
        """
        distance = calculate_haversine_distance(12.9716, 77.5946, 28.7041, 77.1025)
        mode, rate = TransportModeFactory.get_mode_and_rate(distance)
        strategy = ShippingStrategyFactory.get_strategy("standard")
        cost = strategy.calculate_cost(distance, 0.5, rate)
        
        assert mode == "aeroplane"
        assert rate == 1.0
        assert 880 < cost < 890  # Allow for rounding
    
    def test_local_delivery_express(self):
        """
        Scenario: Local delivery within 50km, 1kg, express.
        Mini Van (Rate=3)
        Express: 10 + (1.2 * 1) + (50 * 3 * 1) = 10 + 1.2 + 150 = 161.2
        """
        mode, rate = TransportModeFactory.get_mode_and_rate(50)
        strategy = ShippingStrategyFactory.get_strategy("express")
        cost = strategy.calculate_cost(50, 1.0, rate)
        
        assert mode == "mini_van"
        assert rate == 3.0
        assert cost == 161.2


# Run tests if executed directly
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
