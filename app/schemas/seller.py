"""Seller schemas."""
from pydantic import BaseModel
from app.schemas.location import Location


class SellerBase(BaseModel):
    id: str
    name: str


class SellerResponse(SellerBase):
    location: Location
    
    class Config:
        from_attributes = True
    
    @classmethod
    def from_orm_model(cls, seller):
        return cls(
            id=seller.id,
            name=seller.name,
            location=Location(lat=seller.location_lat, lng=seller.location_lng)
        )
