from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class SkillBase(BaseModel):
    name: str
    category: str
    proficiency: int = Field(default=80, ge=0, le=100)
    years: Optional[float] = None
    display_order: int = 0


class SkillCreate(SkillBase):
    pass


class SkillUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    proficiency: Optional[int] = Field(default=None, ge=0, le=100)
    years: Optional[float] = None
    display_order: Optional[int] = None


class SkillOut(SkillBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
