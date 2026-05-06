from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str
    is_owner: bool = False

class UserRead(UserBase):
    id: int
    is_owner: bool

    class Config:
        orm_mode = True

class PhotoBase(BaseModel):
    url: str

class PhotoRead(PhotoBase):
    id: int

    class Config:
        orm_mode = True

class PropertyBase(BaseModel):
    title: str
    description: Optional[str] = None
    price: float
    address: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None

class PropertyCreate(PropertyBase):
    photos: List[PhotoBase] = []

class PropertyRead(PropertyBase):
    id: int
    photos: List[PhotoRead] = []
    owner_id: int

    class Config:
        orm_mode = True

class RentalBase(BaseModel):
    property_id: int
    rent_amount: float
    start_date: datetime
    end_date: Optional[datetime] = None

class RentalCreate(RentalBase):
    pass

class RentalRead(RentalBase):
    id: int
    tenant_id: int

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

    class Config:
        orm_mode = True
