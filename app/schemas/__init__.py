"""Schemas package."""
from app.schemas.location import Location
from app.schemas.customer import CustomerBase, CustomerResponse
from app.schemas.seller import SellerBase, SellerResponse
from app.schemas.warehouse import WarehouseBase, WarehouseResponse, NearestWarehouseResponse
from app.schemas.product import ProductBase, ProductResponse
from app.schemas.shipping import (
    DeliverySpeed,
    ShippingChargeResponse,
    CombinedShippingRequest,
    CombinedShippingResponse
)

__all__ = [
    "Location",
    "CustomerBase", "CustomerResponse",
    "SellerBase", "SellerResponse",
    "WarehouseBase", "WarehouseResponse", "NearestWarehouseResponse",
    "ProductBase", "ProductResponse",
    "DeliverySpeed", "ShippingChargeResponse",
    "CombinedShippingRequest", "CombinedShippingResponse"
]
