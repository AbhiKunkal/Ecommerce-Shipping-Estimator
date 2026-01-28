"""FastAPI application entry point."""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import engine, Base, SessionLocal
from app.controllers.warehouse_controller import router as warehouse_router
from app.controllers.shipping_controller import router as shipping_router
from app.data.data_loader import seed_data


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: create tables and seed data
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_data(db)
    finally:
        db.close()
    yield
    # Shutdown


app = FastAPI(
    title="Jumbotail Shipping Estimator",
    description="API for calculating shipping costs between sellers, warehouses, and customers",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(warehouse_router, prefix="/api/v1")
app.include_router(shipping_router, prefix="/api/v1")


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
