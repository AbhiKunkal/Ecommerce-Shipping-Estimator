"""Product schemas."""
from pydantic import BaseModel


class ProductBase(BaseModel):
    id: str
    seller_id: str
    name: str
    selling_price: float
    weight_in_kg: float


class ProductResponse(ProductBase):
    class Config:
        from_attributes = True
