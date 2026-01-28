"""Warehouse schemas."""
from pydantic import BaseModel
from app.schemas.location import Location


class WarehouseBase(BaseModel):
    id: str


class WarehouseResponse(WarehouseBase):
    location: Location
    
    class Config:
        from_attributes = True


class NearestWarehouseResponse(BaseModel):
    warehouse: WarehouseResponse
    sellerId: str
    productId: str
    distanceKm: float
