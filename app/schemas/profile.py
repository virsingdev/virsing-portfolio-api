from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, EmailStr, HttpUrl


class ProfileOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    tagline: str
    bio: str
    location: str
    availability: str
    email: EmailStr
    github_url: Optional[str] = None
    linkedin_url: Optional[str] = None
    twitter_url: Optional[str] = None
    website_url: Optional[str] = None
    resume_pdf_url: Optional[str] = None
    portrait_url: Optional[str] = None
    hero_eyebrow: str
    is_available: bool
    updated_at: datetime


class ProfileUpdate(BaseModel):
    full_name: Optional[str] = None
    tagline: Optional[str] = None
    bio: Optional[str] = None
    location: Optional[str] = None
    availability: Optional[str] = None
    email: Optional[EmailStr] = None
    github_url: Optional[str] = None
    linkedin_url: Optional[str] = None
    twitter_url: Optional[str] = None
    website_url: Optional[str] = None
    resume_pdf_url: Optional[str] = None
    portrait_url: Optional[str] = None
    hero_eyebrow: Optional[str] = None
    is_available: Optional[bool] = None
