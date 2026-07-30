from pydantic import BaseModel, Field
from typing import Optional, List

class UserCreate(BaseModel):
    model_config = {"from_attributes": True}
    role: str = Field(min_length=1)
    username: str = Field(min_length=1)
    password_hash: str = Field(min_length=1)
    email: str = Field(min_length=1)

class UserUpdate(BaseModel):
    model_config = {"from_attributes": True}
    role: Optional[str] = Field(default=None, min_length=1)
    username: Optional[str] = Field(default=None, min_length=1)
    password_hash: Optional[str] = Field(default=None, min_length=1)
    email: Optional[str] = Field(default=None, min_length=1)

class UserResponse(BaseModel):
    id: int
    role: Optional[str] = None
    username: Optional[str] = None
    email: Optional[str] = None
    properties: List[dict] = []

    class Config:
        from_attributes = True

