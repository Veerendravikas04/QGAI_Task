from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class Property(BaseModel):
    id: str
    title: str
    price_gbp: float
    bedrooms: int
    lat: float
    lon: float
    postcode: Optional[str]
    updated_at: Optional[datetime]
    source_id: Optional[str]
    nearest_station: Optional[str] = None
    distance_km: Optional[float] = None

class Query(BaseModel):
    area_or_postcode: Optional[str]
    max_price_gbp: Optional[float]
    bedrooms: Optional[int]

class RankedProperty(BaseModel):
    id: str
    score: float
    rationale: str
    citations: List[str]
