from datetime import date, datetime
from typing import List, Optional
from pydantic import BaseModel, ConfigDict


class ExperienceBase(BaseModel):
    company: str
    role: str
    location: Optional[str] = None
    start_date: date
    end_date: Optional[date] = None
    is_current: bool = False
    description: str
    highlights: List[str] = []
    tech_stack: List[str] = []
    display_order: int = 0


class ExperienceCreate(ExperienceBase):
    pass


class ExperienceUpdate(BaseModel):
    company: Optional[str] = None
    role: Optional[str] = None
    location: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    is_current: Optional[bool] = None
    description: Optional[str] = None
    highlights: Optional[List[str]] = None
    tech_stack: Optional[List[str]] = None
    display_order: Optional[int] = None


class ExperienceOut(ExperienceBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
