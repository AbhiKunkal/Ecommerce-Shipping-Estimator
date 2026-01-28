"""Shipping API endpoints."""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.shipping_service import ShippingService
from app.schemas.shipping import (
    DeliverySpeed, ShippingChargeResponse,
    CombinedShippingRequest, CombinedShippingResponse
)
from app.schemas.warehouse import WarehouseResponse
from app.schemas.location import Location

router = APIRouter()


@router.get("/shipping-charge", response_model=ShippingChargeResponse)
async def get_shipping_charge(
    warehouse_id: str = Query(..., alias="warehouseId"),
    customer_id: str = Query(..., alias="customerId"),
    delivery_speed: DeliverySpeed = Query(..., alias="deliverySpeed"),
    weight_kg: float = Query(1.0, alias="weightKg"),
    db: Session = Depends(get_db)
):
    """Calculate shipping charge from warehouse to customer."""
    service = ShippingService(db)
    
    try:
        result = service.calculate_shipping_charge(
            warehouse_id, customer_id, delivery_speed, weight_kg
        )
        
        return ShippingChargeResponse(
            warehouseId=result["warehouse_id"],
            customerId=result["customer_id"],
            distanceKm=result["distance_km"],
            transportMode=result["transport_mode"],
            ratePerKmPerKg=result["rate_per_km_per_kg"],
            deliverySpeed=result["delivery_speed"],
            shippingCost=result["shipping_cost"],
            weightKg=result["weight_kg"]
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/shipping-charge/calculate", response_model=CombinedShippingResponse)
async def calculate_combined_shipping(
    request: CombinedShippingRequest,
    db: Session = Depends(get_db)
):
    """Find nearest warehouse and calculate shipping in one request."""
    service = ShippingService(db)
    
    try:
        result = service.calculate_combined_shipping(
            request.seller_id, request.customer_id, request.delivery_speed
        )
        
        warehouse = result["nearest_warehouse"]
        
        return CombinedShippingResponse(
            nearestWarehouse=WarehouseResponse(
                id=warehouse.id,
                location=Location(lat=warehouse.location_lat, lng=warehouse.location_lng)
            ),
            sellerToWarehouseDistanceKm=result["seller_to_warehouse_distance_km"],
            warehouseToCustomerDistanceKm=result["warehouse_to_customer_distance_km"],
            transportMode=result["transport_mode"],
            ratePerKmPerKg=result["rate_per_km_per_kg"],
            deliverySpeed=result["delivery_speed"],
            shippingCost=result["shipping_cost"]
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
