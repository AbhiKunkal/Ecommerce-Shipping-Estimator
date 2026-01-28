"""Warehouse repository for database operations."""
from sqlalchemy.orm import Session
from app.models.warehouse import Warehouse


class WarehouseRepository:
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, warehouse_id):
        return self.db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    
    def get_all(self):
        return self.db.query(Warehouse).all()
    
    def create(self, warehouse):
        self.db.add(warehouse)
        self.db.commit()
        self.db.refresh(warehouse)
        return warehouse
    
    def exists(self, warehouse_id):
        return self.db.query(Warehouse).filter(Warehouse.id == warehouse_id).first() is not None
