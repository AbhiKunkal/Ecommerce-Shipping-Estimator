"""Shipping schemas."""
from enum import Enum
from pydantic import BaseModel, Field
from app.schemas.warehouse import WarehouseResponse


class DeliverySpeed(str, Enum):
    STANDARD = "standard"
    EXPRESS = "express"


class TransportMode(str, Enum):
    MINI_VAN = "mini_van"
    TRUCK = "truck"
    AEROPLANE = "aeroplane"


class ShippingChargeResponse(BaseModel):
    warehouseId: str
    customerId: str
    distanceKm: float
    transportMode: str
    ratePerKmPerKg: float
    deliverySpeed: str
    shippingCost: float
    weightKg: float


class CombinedShippingRequest(BaseModel):
    seller_id: str = Field(..., alias="sellerId")
    customer_id: str = Field(..., alias="customerId")
    delivery_speed: DeliverySpeed = Field(..., alias="deliverySpeed")
    
    class Config:
        populate_by_name = True


class CombinedShippingResponse(BaseModel):
    nearestWarehouse: WarehouseResponse
    sellerToWarehouseDistanceKm: float
    warehouseToCustomerDistanceKm: float
    transportMode: str
    ratePerKmPerKg: float
    deliverySpeed: str
    shippingCost: float
