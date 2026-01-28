"""Customer schemas."""
from pydantic import BaseModel
from app.schemas.location import Location


class CustomerBase(BaseModel):
    id: str
    name: str
    phone_number: str


class CustomerResponse(CustomerBase):
    location: Location
    
    class Config:
        from_attributes = True
    
    @classmethod
    def from_orm_model(cls, customer):
        return cls(
            id=customer.id,
            name=customer.name,
            phone_number=customer.phone_number,
            location=Location(lat=customer.location_lat, lng=customer.location_lng)
        )
