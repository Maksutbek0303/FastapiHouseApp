from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import RoleCHOICES, TypeChoices, ConditionChoices
from datetime import date, datetime

class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    phone_number: Optional[str]
    password: str
    avatar: Optional[str]
    role: RoleCHOICES
    date_registered: date

class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    phone_number: Optional[str]
    password: str
    avatar: Optional[str]

class UserLoginSchema(BaseModel):
    username: str
    password: str



class RegionOutSchema(BaseModel):
    id: int
    region_name: str

class RegionInputSchema(BaseModel):
    region_name: str

class CityOutSchema(BaseModel):
    id: int
    region_id: int
    title: str

class CityInputSchema(BaseModel):
    region_id: int
    title: str

class DistrictOutSchema(BaseModel):
    id: int
    city_id: int
    title: str

class DistrictInputSchema(BaseModel):
    city_id: int
    title: str


class PropertyOutSchema(BaseModel):
    id: int
    title: str
    photo: str
    description: str
    type: TypeChoices
    region_id: int
    city_id: int
    district_id: int
    address: str
    area: int
    price: int
    rooms: int
    floor: int
    total_floors: int
    condition: ConditionChoices
    documents: bool
    seller_id: int
    crated_date: datetime

class PropertyInputSchema(BaseModel):
    title: str
    photo: str
    description: str
    region_id: int
    city_id: int
    district_id: int
    address: str
    area: int
    price: int
    rooms: int
    floor: int
    total_floors: int
    condition: ConditionChoices
    documents: bool
    seller_id: int


class ImageOutSchema(BaseModel):
    id: int
    image: str
    property_id: int

class ImageInputSchema(BaseModel):
    image: str
    property_id: int

class ReviewOutSchema(BaseModel):
    id: int
    author_id: int
    seller_id: int
    rating: int
    comment: str
    create_at: datetime

class ReviewInputSchema(BaseModel):
    author_id: int
    seller_id: int
    rating: int
    comment: str

class HousePredictSchema(BaseModel):
    GrLivArea: int
    YearBuilt: int
    GarageCars: int
    TotalBsmtSF: int
    FullBath: int
    OverallQual: int
    Neighborhood: str

