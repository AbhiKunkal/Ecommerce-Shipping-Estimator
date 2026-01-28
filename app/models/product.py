"""Product Model"""
from sqlalchemy import Column, String, Float, Boolean, DateTime, Integer, Text, ForeignKey
from sqlalchemy.sql import func
from app.database import Base


class Product(Base):
    """Product entity with pricing, inventory and shipping details."""
    
    __tablename__ = "products"
    
    id = Column(String, primary_key=True, index=True)
    seller_id = Column(String, ForeignKey("sellers.id"), nullable=False, index=True)
    
    name = Column(String(500), nullable=False)
    description = Column(Text, nullable=True)
    
    category = Column(String(100), nullable=True)
    subcategory = Column(String(100), nullable=True)
    brand = Column(String(100), nullable=True)
    
    selling_price = Column(Float, nullable=False)
    mrp = Column(Float, nullable=True)
    cost_price = Column(Float, nullable=True)
    
    # Weight is parsed from strings like "0.5kg" or "500g"
    weight_in_kg = Column(Float, nullable=False)
    dimensions = Column(String(50), nullable=True)
    
    unit = Column(String(20), default="piece")
    pack_size = Column(Integer, default=1)
    
    hsn_code = Column(String(20), nullable=True)
    gst_rate = Column(Float, default=18.0)
    
    stock_quantity = Column(Integer, default=0)
    reorder_level = Column(Integer, default=10)
    min_order_quantity = Column(Integer, default=1)
    max_order_quantity = Column(Integer, default=100)
    
    is_active = Column(Boolean, default=True)
    is_featured = Column(Boolean, default=False)
    
    is_perishable = Column(Boolean, default=False)
    requires_cold_chain = Column(Boolean, default=False)
    shelf_life_days = Column(Integer, nullable=True)
    
    image_url = Column(String(500), nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Product(id={self.id}, name={self.name})>"
    
    def is_available(self):
        return self.is_active and self.stock_quantity > 0
    
    def get_discount_percent(self):
        if self.mrp and self.mrp > self.selling_price:
            return round((self.mrp - self.selling_price) / self.mrp * 100, 1)
        return 0.0
    
    def needs_reorder(self):
        return self.stock_quantity <= self.reorder_level
