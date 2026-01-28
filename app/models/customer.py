"""Customer Model"""
from sqlalchemy import Column, String, Float, Boolean, DateTime, Text
from sqlalchemy.sql import func
from app.database import Base


class Customer(Base):
    """Customer entity with delivery location and credit management."""
    
    __tablename__ = "customers"
    
    id = Column(String, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    phone_number = Column(String(20), nullable=False, index=True)
    email = Column(String(255), nullable=True)
    
    # Delivery coordinates
    location_lat = Column(Float, nullable=False)
    location_lng = Column(Float, nullable=False)
    
    address_line1 = Column(String(500), nullable=True)
    address_line2 = Column(String(500), nullable=True)
    city = Column(String(100), nullable=True)
    state = Column(String(100), nullable=True)
    pincode = Column(String(10), nullable=True)
    landmark = Column(String(255), nullable=True)
    
    customer_type = Column(String(50), default="RETAIL")  # RETAIL, WHOLESALE, KIRANA
    
    is_verified = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    
    # Credit management for Kirana owners
    credit_limit = Column(Float, default=0.0)
    outstanding_balance = Column(Float, default=0.0)
    gst_number = Column(String(20), nullable=True)
    
    preferred_delivery_time = Column(String(50), nullable=True)
    notes = Column(Text, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Customer(id={self.id}, name={self.name})>"
    
    def is_serviceable(self):
        return self.is_active and self.is_verified
    
    def has_credit_available(self, amount):
        available = self.credit_limit - self.outstanding_balance
        return available >= amount
