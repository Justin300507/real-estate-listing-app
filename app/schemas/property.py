from pydantic import BaseModel, Field
from typing import Optional

class PropertyCreate(BaseModel):
    model_config = {"from_attributes": True}
    price: float = Field(...)
    location: str = Field(min_length=1)
    size: int = Field(...)
    description: Optional[str] = None
    photos: Optional[str] = None

class PropertyUpdate(BaseModel):
    model_config = {"from_attributes": True}
    price: Optional[float] = None
    location: Optional[str] = None
    size: Optional[int] = None
    description: Optional[str] = None
    photos: Optional[str] = None

class PropertyResponse(BaseModel):
    id: int
    price: Optional[float] = None
    location: Optional[str] = None
    size: Optional[int] = None
    description: Optional[str] = None
    photos: Optional[str] = None

    class Config:
        from_attributes = True