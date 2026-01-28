# Jumbotail Shipping Estimator

A production-ready FastAPI backend for calculating shipping costs between sellers, warehouses, and customers. Built with clean architecture, design patterns, and comprehensive testing.

## 🚀 Features

- **Haversine Distance Calculation** - Accurate great-circle distance between coordinates
- **Dynamic Transport Mode Selection** - Mini Van, Truck, or Aeroplane based on distance
- **Flexible Shipping Strategies** - Standard & Express delivery with extensible patterns
- **In-Memory Caching** - Fast response times with TTL-based cache
- **Comprehensive Exception Handling** - Graceful error responses with detailed messages

## 📋 Technology Stack

| Component | Technology |
|-----------|------------|
| Framework | FastAPI |
| Database | SQLite + SQLAlchemy ORM |
| Validation | Pydantic |
| Server | Uvicorn |
| Testing | Pytest (38 tests) |
| Architecture | MVC + Repository Pattern |

## 🏗️ Project Structure

```
jumbotail-shipping-estimator/
├── app/
│   ├── main.py                 # FastAPI application entry
│   ├── database.py             # SQLite configuration
│   ├── cache.py                # In-memory caching with TTL
│   ├── exceptions.py           # Custom exception classes
│   ├── models/                 # SQLAlchemy ORM models
│   │   ├── customer.py         # Customer with credit, address
│   │   ├── seller.py           # Seller with ratings, business info
│   │   ├── warehouse.py        # Warehouse with capacity, operations
│   │   └── product.py          # Product with inventory, pricing
│   ├── schemas/                # Pydantic request/response schemas
│   ├── repositories/           # Data access layer (CRUD)
│   ├── services/               # Business logic layer
│   ├── controllers/            # API route handlers
│   ├── strategies/             # Design patterns
│   │   ├── shipping_strategy.py    # Strategy Pattern
│   │   └── transport_mode.py       # Factory Pattern
│   ├── utils/
│   │   ├── haversine.py        # Distance calculation
│   │   └── weight_parser.py    # Weight string parser
│   └── data/
│       └── data_loader.py      # Database seeding
├── tests/
│   └── test_shipping.py        # Unit tests (38 passing)
├── requirements.txt
├── run.py
└── README.md
```

## 🔧 Installation

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## ▶️ Running the Application

```bash
python run.py
```

Server starts at `http://localhost:8000`

### API Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📡 API Endpoints

### 1. Find Nearest Warehouse
```http
GET /api/v1/warehouse/nearest?sellerId={id}&productId={id}
```
Returns the warehouse closest to the seller's location using Haversine distance.

**Response:**
```json
{
  "warehouse": { "id": "BLR_WAREHOUSE", "location": { "lat": 12.97, "lng": 77.59 } },
  "sellerId": "SELLER-001",
  "productId": "PROD-001",
  "distanceKm": 5.18
}
```

### 2. Calculate Shipping Charge
```http
GET /api/v1/shipping-charge?warehouseId={id}&customerId={id}&deliverySpeed={standard|express}&weightKg={weight}
```

**Response:**
```json
{
  "warehouseId": "BLR_WAREHOUSE",
  "customerId": "CUST-456",
  "distanceKm": 1750.11,
  "transportMode": "aeroplane",
  "ratePerKmPerKg": 1.0,
  "deliverySpeed": "standard",
  "shippingCost": 885.05,
  "weightKg": 0.5
}
```

### 3. Combined Shipping Calculation
```http
POST /api/v1/shipping-charge/calculate
Content-Type: application/json

{
  "sellerId": "SELLER-001",
  "customerId": "CUST-456",
  "deliverySpeed": "express"
}
```

## 📊 Business Logic

### Transport Mode Selection
| Distance (km) | Mode | Rate (₹/km/kg) |
|---------------|------|----------------|
| ≤ 100 | Mini Van | 3.0 |
| 100 < d ≤ 500 | Truck | 2.0 |
| > 500 | Aeroplane | 1.0 |

### Shipping Cost Formulas
| Delivery | Formula |
|----------|---------|
| **Standard** | `10 + (Distance × Rate × Weight)` |
| **Express** | `10 + (1.2 × Weight) + (Distance × Rate × Weight)` |

## 🎨 Design Patterns

### Strategy Pattern (Shipping Calculation)
```python
from app.strategies import ShippingStrategyFactory

strategy = ShippingStrategyFactory.get_strategy("express")
cost = strategy.calculate_cost(distance_km=100, weight_kg=0.5, rate=3.0)
```

### Factory Pattern (Transport Mode)
```python
from app.strategies import TransportModeFactory

mode, rate = TransportModeFactory.get_mode_and_rate(distance_km=250)
# Returns: ("truck", 2.0)
```

## ✅ Testing

```bash
# Run all tests
python -m pytest tests/ -v

# Output: 38 passed ✅
```

### Test Coverage
- Haversine distance calculations
- Weight string parsing (kg, g, gram, kilogram)
- Transport mode boundaries (100km, 500km)
- Shipping cost formulas (Standard, Express)
- Caching functionality
- End-to-end scenarios

## 🗃️ Sample Data

The application seeds these entities on startup:

| Entity | Count | Examples |
|--------|-------|----------|
| Sellers | 4 | Nestle, Amul, Britannia, Parle |
| Customers | 5 | Kirana stores across India |
| Warehouses | 5 | BLR, DEL, MUM, HYD, CHE |
| Products | 9 | Maggi, KitKat, Amul Butter, Parle-G |

## 📝 Extended Entity Attributes

### Customer
- Credit management (credit_limit, outstanding_balance)
- Full address with landmark
- Customer type: RETAIL, WHOLESALE, KIRANA
- GST number, preferred delivery time

### Seller  
- Business metrics (rating, total_orders)
- Commission rate, minimum order value
- Business type: MANUFACTURER, DISTRIBUTOR, WHOLESALER

### Warehouse
- Capacity and utilization tracking
- Cold storage availability
- Service radius and operating hours

### Product
- Pricing: MRP, selling price, cost price
- Inventory: stock quantity, reorder level
- Tax: HSN code, GST rate
- Handling: perishable, cold chain required

## 🔒 Error Handling

Custom exceptions with proper HTTP status codes:

| Exception | Status | Use Case |
|-----------|--------|----------|
| `SellerNotFoundException` | 404 | Seller ID not found |
| `CustomerNotFoundException` | 404 | Customer ID not found |
| `WarehouseNotFoundException` | 404 | Warehouse ID not found |
| `NoWarehousesAvailableException` | 404 | No warehouses in system |
| `ProductSellerMismatchException` | 400 | Product doesn't belong to seller |
| `InvalidWeightException` | 400 | Invalid weight format |

## 📄 License

MIT License
