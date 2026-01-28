"""Warehouse Model"""
from sqlalchemy import Column, String, Float, Boolean, DateTime, Integer
from sqlalchemy.sql import func
from app.database import Base


class Warehouse(Base):
    """Warehouse entity with capacity and operational details."""
    
    __tablename__ = "warehouses"
    
    id = Column(String, primary_key=True, index=True)
    name = Column(String(255), nullable=True)
    
    location_lat = Column(Float, nullable=False)
    location_lng = Column(Float, nullable=False)
    
    address = Column(String(500), nullable=True)
    city = Column(String(100), nullable=True)
    state = Column(String(100), nullable=True)
    pincode = Column(String(10), nullable=True)
    
    capacity_cubic_meters = Column(Float, default=10000.0)
    current_utilization_percent = Column(Float, default=50.0)
    
    manager_name = Column(String(255), nullable=True)
    contact_number = Column(String(20), nullable=True)
    email = Column(String(255), nullable=True)
    
    operating_hours = Column(String(50), default="6AM-10PM")
    is_active = Column(Boolean, default=True)
    is_accepting_inventory = Column(Boolean, default=True)
    
    supported_transport_modes = Column(String(100), default="mini_van,truck,aeroplane")
    min_dispatch_time_hours = Column(Integer, default=2)
    
    zones_served = Column(String(1000), nullable=True)
    max_service_radius_km = Column(Float, default=2000.0)
    
    cold_storage_available = Column(Boolean, default=False)
    hazmat_certified = Column(Boolean, default=False)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Warehouse(id={self.id}, city={self.city})>"
    
    def is_operational(self):
        return self.is_active
    
    def has_capacity(self, required_percent=10.0):
        available = 100.0 - self.current_utilization_percent
        return available >= required_percent
    
    def get_supported_modes_list(self):
        if self.supported_transport_modes:
            return [m.strip() for m in self.supported_transport_modes.split(",")]
        return []
