"""Product repository for database operations."""
from sqlalchemy.orm import Session
from app.models.product import Product


class ProductRepository:
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, product_id):
        return self.db.query(Product).filter(Product.id == product_id).first()
    
    def get_all(self):
        return self.db.query(Product).all()
    
    def get_by_seller_id(self, seller_id):
        return self.db.query(Product).filter(Product.seller_id == seller_id).all()
    
    def create(self, product):
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product
    
    def exists(self, product_id):
        return self.db.query(Product).filter(Product.id == product_id).first() is not None
