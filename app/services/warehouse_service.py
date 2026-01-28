"""Warehouse service for finding nearest warehouse."""
from sqlalchemy.orm import Session
from app.repositories.warehouse_repository import WarehouseRepository
from app.repositories.seller_repository import SellerRepository
from app.repositories.product_repository import ProductRepository
from app.utils.haversine import calculate_haversine_distance


class WarehouseService:
    
    def __init__(self, db: Session):
        self.db = db
        self.warehouse_repo = WarehouseRepository(db)
        self.seller_repo = SellerRepository(db)
        self.product_repo = ProductRepository(db)
    
    def find_nearest_warehouse(self, seller_id, product_id):
        """Find the warehouse closest to the seller using Haversine distance."""
        seller = self.seller_repo.get_by_id(seller_id)
        if not seller:
            raise ValueError(f"Seller '{seller_id}' not found")
        
        product = self.product_repo.get_by_id(product_id)
        if not product:
            raise ValueError(f"Product '{product_id}' not found")
        
        if product.seller_id != seller_id:
            raise ValueError(f"Product '{product_id}' does not belong to seller '{seller_id}'")
        
        warehouses = self.warehouse_repo.get_all()
        if not warehouses:
            return None, None
        
        nearest = None
        min_distance = float('inf')
        
        for warehouse in warehouses:
            distance = calculate_haversine_distance(
                seller.location_lat, seller.location_lng,
                warehouse.location_lat, warehouse.location_lng
            )
            if distance < min_distance:
                min_distance = distance
                nearest = warehouse
        
        return nearest, min_distance
    
    def get_warehouse_by_id(self, warehouse_id):
        return self.warehouse_repo.get_by_id(warehouse_id)
