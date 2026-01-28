"""Customer repository for database operations."""
from sqlalchemy.orm import Session
from app.models.customer import Customer


class CustomerRepository:
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, customer_id):
        return self.db.query(Customer).filter(Customer.id == customer_id).first()
    
    def get_all(self):
        return self.db.query(Customer).all()
    
    def create(self, customer):
        self.db.add(customer)
        self.db.commit()
        self.db.refresh(customer)
        return customer
    
    def exists(self, customer_id):
        return self.db.query(Customer).filter(Customer.id == customer_id).first() is not None
