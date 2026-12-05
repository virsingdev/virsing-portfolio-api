
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, field_validator


class ProjectBase(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    slug: str = Field(min_length=1, max_length=220)
    summary: str = Field(min_length=1)
    content: str | None = None
    architecture: str | None = None
    tech_stack: list[str] = Field(default_factory=list)
    impact_metric: str | None = Field(default=None, max_length=120)
    live_url: HttpUrl | None = None
    github_url: HttpUrl | None = None
    image_url: str | None = Field(default=None, max_length=512)
    featured: bool = False
    display_order: int = 0
    is_published: bool = True

    @field_validator("title", "slug", "summary")
    @classmethod
    def validate_required_strings(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("This field cannot be empty")
        return value


class ProjectCreate(ProjectBase):
    pass


class ProjectUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    slug: str | None = Field(default=None, min_length=1, max_length=220)
    summary: str | None = Field(default=None, min_length=1)
    content: str | None = None
    architecture: str | None = None
    tech_stack: list[str] | None = None
    impact_metric: str | None = Field(default=None, max_length=120)
    live_url: HttpUrl | None = None
    github_url: HttpUrl | None = None
    image_url: str | None = Field(default=None, max_length=512)
    featured: bool | None = None
    display_order: int | None = None
    is_published: bool | None = None

    @field_validator("title", "slug", "summary")
    @classmethod
    def validate_optional_strings(cls, value: str | None) -> str | None:
        if value is not None:
            value = value.strip()
            if not value:
                raise ValueError("This field cannot be empty")
        return value


class ProjectOut(ProjectBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
