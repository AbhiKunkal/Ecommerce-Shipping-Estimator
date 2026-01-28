"""Location schema."""
from pydantic import BaseModel, Field


class Location(BaseModel):
    lat: float = Field(..., description="Latitude")
    lng: float = Field(..., description="Longitude")

    class Config:
        json_schema_extra = {"example": {"lat": 12.9716, "lng": 77.5946}}
