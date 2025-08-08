from datetime import datetime
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List

class Coords(BaseModel):
    latitude: str
    longitude: str
    height: str

class Level(BaseModel):
    winter: Optional[str] = Field(None, max_length=10)
    summer: Optional[str] = Field(None, max_length=10)
    autumn: Optional[str] = Field(None, max_length=10)
    spring: Optional[str] = Field(None, max_length=10)

class UserBase(BaseModel):
    email: EmailStr
    fam: str = Field(..., max_length=50)
    name: str = Field(..., max_length=50)
    otc: Optional[str] = Field(None, max_length=50)
    phone: str = Field(..., max_length=20)

class PerevalCreate(BaseModel):
    beauty_title: str = Field(..., max_length=255)
    title: str = Field(..., max_length=255)
    other_titles: Optional[str] = Field(None, max_length=255)
    connect: Optional[str] = Field(None, max_length=255)
    user: UserBase
    coords: Coords
    level: Level

class PerevalUpdate(BaseModel):
    beauty_title: Optional[str] = Field(None, max_length=255)
    title: Optional[str] = Field(None, max_length=255)
    other_titles: Optional[str] = Field(None, max_length=255)
    connect: Optional[str] = Field(None, max_length=255)
    coords: Optional[Coords]
    level: Optional[Level]

class PerevalOut(PerevalCreate):
    id: int
    status: str
    add_time: datetime