from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class MessageCreate(BaseModel):
    name: str = Field(..., max_length=120)
    email: EmailStr
    subject: Optional[str] = Field(None, max_length=200)
    body: str = Field(..., min_length=10, max_length=5000)


class MessageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    subject: Optional[str] = None
    body: str
    is_read: bool
    is_archived: bool
    created_at: datetime
