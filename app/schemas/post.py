from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, Field


class PostBase(BaseModel):
    title: str = Field(..., max_length=240)
    slug: str = Field(..., max_length=260)
    excerpt: Optional[str] = None
    content: str
    tags: List[str] = []
    reading_time_minutes: int = 5
    cover_image_url: Optional[str] = None
    is_published: bool = False


class PostCreate(PostBase):
    pass


class PostUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    excerpt: Optional[str] = None
    content: Optional[str] = None
    tags: Optional[List[str]] = None
    reading_time_minutes: Optional[int] = None
    cover_image_url: Optional[str] = None
    is_published: Optional[bool] = None


class PostOut(PostBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    published_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
