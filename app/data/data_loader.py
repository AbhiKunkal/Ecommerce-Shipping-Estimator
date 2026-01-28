"""Database seeder with sample data."""
from sqlalchemy.orm import Session
from app.models.customer import Customer
from app.models.seller import Seller
from app.models.warehouse import Warehouse
from app.models.product import Product
from app.utils.weight_parser import parse_weight


def seed_data(db: Session):
    """Seed database with sample data for testing."""
    
    # Skip if already seeded
    if db.query(Seller).first():
        print("Database already seeded. Skipping...")
        return
    
    print("Seeding database with sample data...")
    
    # Sellers
    sellers = [
        Seller(id="SELLER-001", name="Nestle India", location_lat=12.9352, location_lng=77.6245,
               city="Bangalore", business_type="MANUFACTURER", is_verified=True, is_active=True),
        Seller(id="SELLER-002", name="Amul (GCMMF)", location_lat=23.0225, location_lng=72.5714,
               city="Ahmedabad", business_type="MANUFACTURER", is_verified=True, is_active=True),
        Seller(id="SELLER-003", name="Britannia", location_lat=13.0827, location_lng=80.2707,
               city="Chennai", business_type="MANUFACTURER", is_verified=True, is_active=True),
        Seller(id="SELLER-004", name="Parle Products", location_lat=19.0760, location_lng=72.8777,
               city="Mumbai", business_type="MANUFACTURER", is_verified=True, is_active=True),
    ]
    
    # Customers
    customers = [
        Customer(id="CUST-123", name="Rajesh Kumar Kirana", phone_number="+91-9876543210",
                 location_lat=12.9716, location_lng=77.5946, city="Bangalore",
                 customer_type="KIRANA", is_verified=True, is_active=True),
        Customer(id="CUST-456", name="Priya Sharma Store", phone_number="+91-9876543211",
                 location_lat=28.7041, location_lng=77.1025, city="Delhi",
                 customer_type="KIRANA", is_verified=True, is_active=True),
        Customer(id="CUST-789", name="Amit Patel Supermart", phone_number="+91-9876543212",
                 location_lat=19.0760, location_lng=72.8777, city="Mumbai",
                 customer_type="WHOLESALE", is_verified=True, is_active=True),
        Customer(id="CUST-101", name="Sunita Reddy Provisions", phone_number="+91-9876543213",
                 location_lat=17.3850, location_lng=78.4867, city="Hyderabad",
                 customer_type="KIRANA", is_verified=True, is_active=True),
        Customer(id="CUST-102", name="Vikram Singh Stores", phone_number="+91-9876543214",
                 location_lat=22.5726, location_lng=88.3639, city="Kolkata",
                 customer_type="RETAIL", is_verified=True, is_active=True),
    ]
    
    # Warehouses
    warehouses = [
        Warehouse(id="BLR_WAREHOUSE", name="Jumbotail Bangalore", location_lat=12.9716, location_lng=77.5946,
                  city="Bangalore", is_active=True, cold_storage_available=True),
        Warehouse(id="DEL_WAREHOUSE", name="Jumbotail Delhi", location_lat=28.7041, location_lng=77.1025,
                  city="Delhi", is_active=True, cold_storage_available=True),
        Warehouse(id="MUM_WAREHOUSE", name="Jumbotail Mumbai", location_lat=19.0760, location_lng=72.8777,
                  city="Mumbai", is_active=True, cold_storage_available=True),
        Warehouse(id="HYD_WAREHOUSE", name="Jumbotail Hyderabad", location_lat=17.3850, location_lng=78.4867,
                  city="Hyderabad", is_active=True, cold_storage_available=False),
        Warehouse(id="CHE_WAREHOUSE", name="Jumbotail Chennai", location_lat=13.0827, location_lng=80.2707,
                  city="Chennai", is_active=True, cold_storage_available=True),
    ]
    
    # Products
    products_data = [
        {"id": "PROD-001", "seller_id": "SELLER-001", "name": "Maggi 2-Minute Noodles",
         "selling_price": 120.0, "weight": "0.5kg", "category": "FOOD"},
        {"id": "PROD-002", "seller_id": "SELLER-001", "name": "KitKat 4 Finger",
         "selling_price": 50.0, "weight": "200g", "category": "CONFECTIONERY"},
        {"id": "PROD-003", "seller_id": "SELLER-001", "name": "Nescafe Classic",
         "selling_price": 350.0, "weight": "1kg", "category": "BEVERAGES"},
        {"id": "PROD-004", "seller_id": "SELLER-002", "name": "Amul Butter",
         "selling_price": 250.0, "weight": "500g", "category": "DAIRY"},
        {"id": "PROD-005", "seller_id": "SELLER-002", "name": "Amul Cheese Slices",
         "selling_price": 180.0, "weight": "400g", "category": "DAIRY"},
        {"id": "PROD-006", "seller_id": "SELLER-003", "name": "Good Day Cookies",
         "selling_price": 80.0, "weight": "0.3kg", "category": "BAKERY"},
        {"id": "PROD-007", "seller_id": "SELLER-003", "name": "Marie Gold Biscuits",
         "selling_price": 65.0, "weight": "250g", "category": "BAKERY"},
        {"id": "PROD-008", "seller_id": "SELLER-004", "name": "Parle-G Biscuits",
         "selling_price": 30.0, "weight": "0.8kg", "category": "BAKERY"},
        {"id": "PROD-009", "seller_id": "SELLER-004", "name": "Monaco Crackers",
         "selling_price": 45.0, "weight": "300g", "category": "SNACKS"},
    ]
    
    # Add to session
    for seller in sellers:
        db.add(seller)
    for customer in customers:
        db.add(customer)
    for warehouse in warehouses:
        db.add(warehouse)
    
    for p in products_data:
        product = Product(
            id=p["id"], seller_id=p["seller_id"], name=p["name"],
            selling_price=p["selling_price"], weight_in_kg=parse_weight(p["weight"]),
            category=p["category"], is_active=True
        )
        db.add(product)
    
    db.commit()
    print(f"Seeded {len(sellers)} sellers, {len(customers)} customers, {len(warehouses)} warehouses, {len(products_data)} products")
