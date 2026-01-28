"""Seller repository for database operations."""
from sqlalchemy.orm import Session
from app.models.seller import Seller


class SellerRepository:
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, seller_id):
        return self.db.query(Seller).filter(Seller.id == seller_id).first()
    
    def get_all(self):
        return self.db.query(Seller).all()
    
    def create(self, seller):
        self.db.add(seller)
        self.db.commit()
        self.db.refresh(seller)
        return seller
    
    def exists(self, seller_id):
        return self.db.query(Seller).filter(Seller.id == seller_id).first() is not None
