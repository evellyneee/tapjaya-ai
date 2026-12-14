
from typing import Optional
from pydantic import BaseModel, Field


# Data menu dari backend TAP JAYA
class Product(BaseModel):
    id: int
    name: str
    category: str
    description: str = ""
    taste: str = ""
    price: float = Field(ge=0)
    available: bool = True


# Preferensi pelanggan
class MenuPreference(BaseModel):
    category: Optional[str] = None
    taste: Optional[str] = None
    min_price: Optional[float] = Field(default=None, ge=0)
    max_price: Optional[float] = Field(default=None, ge=0)


# Data yang dikirim ke AI
class RecommendationRequest(BaseModel):
    preference: MenuPreference
    products: list[Product]


# Satu hasil rekomendasi
class RecommendedProduct(BaseModel):
    product_id: int
    name: str
    category: str
    price: float
    score: float
    reason: str


# Response API rekomendasi
class RecommendationResponse(BaseModel):
    success: bool
    
    total: int
    recommendations: list[RecommendedProduct]
