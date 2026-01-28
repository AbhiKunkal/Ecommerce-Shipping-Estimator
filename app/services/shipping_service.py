"""Shipping service for cost calculation."""
from sqlalchemy.orm import Session
from app.repositories.warehouse_repository import WarehouseRepository
from app.repositories.customer_repository import CustomerRepository
from app.repositories.seller_repository import SellerRepository
from app.repositories.product_repository import ProductRepository
from app.utils.haversine import calculate_haversine_distance
from app.schemas.shipping import DeliverySpeed

# Transport mode configuration
TRANSPORT_MODES = {
    "mini_van": {"max_distance": 100, "rate": 3.0},
    "truck": {"max_distance": 500, "rate": 2.0},
    "aeroplane": {"max_distance": float('inf'), "rate": 1.0}
}

BASE_COST = 10.0
EXPRESS_WEIGHT_MULTIPLIER = 1.2


class ShippingService:
    
    def __init__(self, db: Session):
        self.db = db
        self.warehouse_repo = WarehouseRepository(db)
        self.customer_repo = CustomerRepository(db)
        self.seller_repo = SellerRepository(db)
        self.product_repo = ProductRepository(db)
    
    def get_transport_mode(self, distance_km):
        """Select transport mode based on distance."""
        if distance_km <= TRANSPORT_MODES["mini_van"]["max_distance"]:
            return "mini_van", TRANSPORT_MODES["mini_van"]["rate"]
        elif distance_km <= TRANSPORT_MODES["truck"]["max_distance"]:
            return "truck", TRANSPORT_MODES["truck"]["rate"]
        return "aeroplane", TRANSPORT_MODES["aeroplane"]["rate"]
    
    def calculate_shipping_cost(self, distance_km, weight_kg, delivery_speed):
        """Calculate cost using the appropriate formula."""
        _, rate = self.get_transport_mode(distance_km)
        distance_cost = distance_km * rate * weight_kg
        
        if delivery_speed == DeliverySpeed.STANDARD:
            return round(BASE_COST + distance_cost, 2)
        else:
            express_surcharge = EXPRESS_WEIGHT_MULTIPLIER * weight_kg
            return round(BASE_COST + express_surcharge + distance_cost, 2)
    
    def calculate_shipping_charge(self, warehouse_id, customer_id, delivery_speed, weight_kg=1.0):
        """Calculate shipping from warehouse to customer."""
        warehouse = self.warehouse_repo.get_by_id(warehouse_id)
        if not warehouse:
            raise ValueError(f"Warehouse '{warehouse_id}' not found")
        
        customer = self.customer_repo.get_by_id(customer_id)
        if not customer:
            raise ValueError(f"Customer '{customer_id}' not found")
        
        distance_km = calculate_haversine_distance(
            warehouse.location_lat, warehouse.location_lng,
            customer.location_lat, customer.location_lng
        )
        
        transport_mode, rate = self.get_transport_mode(distance_km)
        shipping_cost = self.calculate_shipping_cost(distance_km, weight_kg, delivery_speed)
        
        return {
            "warehouse_id": warehouse_id,
            "customer_id": customer_id,
            "distance_km": distance_km,
            "transport_mode": transport_mode,
            "rate_per_km_per_kg": rate,
            "delivery_speed": delivery_speed.value,
            "shipping_cost": shipping_cost,
            "weight_kg": weight_kg
        }
    
    def calculate_combined_shipping(self, seller_id, customer_id, delivery_speed):
        """Find nearest warehouse and calculate shipping in one call."""
        seller = self.seller_repo.get_by_id(seller_id)
        if not seller:
            raise ValueError(f"Seller '{seller_id}' not found")
        
        customer = self.customer_repo.get_by_id(customer_id)
        if not customer:
            raise ValueError(f"Customer '{customer_id}' not found")
        
        # Get average weight of seller's products
        products = self.product_repo.get_by_seller_id(seller_id)
        avg_weight = sum(p.weight_in_kg for p in products) / len(products) if products else 1.0
        
        # Find nearest warehouse
        warehouses = self.warehouse_repo.get_all()
        if not warehouses:
            raise ValueError("No warehouses available")
        
        nearest = None
        min_seller_distance = float('inf')
        
        for warehouse in warehouses:
            dist = calculate_haversine_distance(
                seller.location_lat, seller.location_lng,
                warehouse.location_lat, warehouse.location_lng
            )
            if dist < min_seller_distance:
                min_seller_distance = dist
                nearest = warehouse
        
        # Calculate warehouse to customer distance
        customer_distance = calculate_haversine_distance(
            nearest.location_lat, nearest.location_lng,
            customer.location_lat, customer.location_lng
        )
        
        transport_mode, rate = self.get_transport_mode(customer_distance)
        shipping_cost = self.calculate_shipping_cost(customer_distance, avg_weight, delivery_speed)
        
        return {
            "nearest_warehouse": nearest,
            "seller_to_warehouse_distance_km": min_seller_distance,
            "warehouse_to_customer_distance_km": customer_distance,
            "transport_mode": transport_mode,
            "rate_per_km_per_kg": rate,
            "delivery_speed": delivery_speed.value,
            "shipping_cost": shipping_cost,
            "weight_kg": avg_weight
        }
