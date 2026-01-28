"""Warehouse API endpoints."""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.warehouse_service import WarehouseService
from app.schemas.warehouse import NearestWarehouseResponse, WarehouseResponse
from app.schemas.location import Location

router = APIRouter()


@router.get("/warehouse/nearest", response_model=NearestWarehouseResponse)
async def get_nearest_warehouse(
    seller_id: str = Query(..., alias="sellerId"),
    product_id: str = Query(..., alias="productId"),
    db: Session = Depends(get_db)
):
    """Find the nearest warehouse to a seller's location."""
    service = WarehouseService(db)
    
    try:
        warehouse, distance = service.find_nearest_warehouse(seller_id, product_id)
        
        if warehouse is None:
            raise HTTPException(status_code=404, detail="No warehouses available")
        
        return NearestWarehouseResponse(
            warehouse=WarehouseResponse(
                id=warehouse.id,
                location=Location(lat=warehouse.location_lat, lng=warehouse.location_lng)
            ),
            sellerId=seller_id,
            productId=product_id,
            distanceKm=distance
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
