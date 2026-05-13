from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class CourseCreate(BaseModel):
    title: str
    description: str
    category: str
    price: int


class ProfileUpdate(BaseModel):
    bio: Optional[str] = None
    phone: Optional[str] = None
    profile_image: Optional[str] = None