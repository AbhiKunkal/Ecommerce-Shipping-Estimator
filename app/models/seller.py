"""Seller Model"""
from sqlalchemy import Column, String, Float, Boolean, DateTime, Integer
from sqlalchemy.sql import func
from app.database import Base


class Seller(Base):
    """Seller entity with location for distance calculation."""
    
    __tablename__ = "sellers"
    
    id = Column(String, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    contact_person = Column(String(255), nullable=True)
    phone_number = Column(String(20), nullable=True)
    email = Column(String(255), nullable=True)
    
    # Location for warehouse distance calculation
    location_lat = Column(Float, nullable=False)
    location_lng = Column(Float, nullable=False)
    
    address = Column(String(500), nullable=True)
    city = Column(String(100), nullable=True)
    state = Column(String(100), nullable=True)
    pincode = Column(String(10), nullable=True)
    
    business_type = Column(String(50), default="DISTRIBUTOR")
    product_categories = Column(String(500), nullable=True)
    
    is_verified = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    
    rating = Column(Float, default=0.0)
    total_orders = Column(Integer, default=0)
    
    gst_number = Column(String(20), nullable=True)
    pan_number = Column(String(15), nullable=True)
    bank_account_number = Column(String(30), nullable=True)
    bank_ifsc = Column(String(15), nullable=True)
    
    commission_rate = Column(Float, default=5.0)
    min_order_value = Column(Float, default=0.0)
    delivery_radius_km = Column(Float, default=100.0)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Seller(id={self.id}, name={self.name})>"
    
    def is_available(self):
        return self.is_active and self.is_verified
    
    def get_categories_list(self):
        if self.product_categories:
            return [c.strip() for c in self.product_categories.split(",")]
        return []
