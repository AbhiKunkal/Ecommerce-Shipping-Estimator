"""Factory pattern for transport mode selection based on distance."""
from dataclasses import dataclass


@dataclass
class TransportModeConfig:
    name: str
    display_name: str
    max_distance_km: float
    rate_per_km_per_kg: float
    estimated_days: int


class TransportMode:
    """Base class for transport modes."""
    
    @property
    def config(self):
        raise NotImplementedError
    
    def is_applicable(self, distance_km):
        return distance_km <= self.config.max_distance_km
    
    def get_rate(self):
        return self.config.rate_per_km_per_kg


class MiniVanTransport(TransportMode):
    """Mini Van: <= 100 km, Rs 3/km/kg"""
    
    @property
    def config(self):
        return TransportModeConfig("mini_van", "Mini Van", 100.0, 3.0, 1)


class TruckTransport(TransportMode):
    """Truck: 100-500 km, Rs 2/km/kg"""
    
    @property
    def config(self):
        return TransportModeConfig("truck", "Truck", 500.0, 2.0, 3)


class AeroplaneTransport(TransportMode):
    """Aeroplane: > 500 km, Rs 1/km/kg"""
    
    @property
    def config(self):
        return TransportModeConfig("aeroplane", "Aeroplane", float('inf'), 1.0, 2)


class TransportModeFactory:
    """Factory for selecting transport mode based on distance."""
    
    _modes = [MiniVanTransport(), TruckTransport(), AeroplaneTransport()]
    
    @classmethod
    def get_transport_mode(cls, distance_km):
        for mode in cls._modes:
            if mode.is_applicable(distance_km):
                return mode
        return cls._modes[-1]
    
    @classmethod
    def get_mode_and_rate(cls, distance_km):
        mode = cls.get_transport_mode(distance_km)
        return mode.config.name, mode.config.rate_per_km_per_kg
