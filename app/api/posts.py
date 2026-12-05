from datetime import datetime, timezone
from typing import Annotated, List, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_active_superuser
from app.core.database import get_db
from app.models.post import Post
from app.models.user import User
from app.schemas.post import PostCreate, PostOut, PostUpdate

router = APIRouter(prefix="/posts", tags=["posts"])


def calc_reading_time(content: str) -> int:
    words = len(content.split())
    return max(1, round(words / 200))


@router.get("", response_model=List[PostOut])
async def list_posts(
    db: Annotated[AsyncSession, Depends(get_db)],
    published_only: bool = True,
) -> List[Post]:
    query = select(Post).order_by(Post.published_at.desc().nullslast(), Post.created_at.desc())
    if published_only:
        query = query.where(Post.is_published.is_(True))
    result = await db.execute(query)
    return list(result.scalars().all())


@router.get("/{slug}", response_model=PostOut)
async def get_post(
    slug: str,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Post:
    result = await db.execute(select(Post).where(Post.slug == slug))
    post = result.scalar_one_or_none()
    if not post or not post.is_published:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@router.post("", response_model=PostOut, status_code=201)
async def create_post(
    payload: PostCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> Post:
    data = payload.model_dump()
    if not data.get("reading_time_minutes"):
        data["reading_time_minutes"] = calc_reading_time(data["content"])
    if data.get("is_published") and not data.get("published_at"):
        data["published_at"] = datetime.now(timezone.utc)
    post = Post(**data)
    db.add(post)
    await db.flush()
    await db.refresh(post)
    return post


@router.put("/{post_id}", response_model=PostOut)
async def update_post(
    post_id: int,
    payload: PostUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> Post:
    result = await db.execute(select(Post).where(Post.id == post_id))
    post = result.scalar_one_or_none()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    data = payload.model_dump(exclude_unset=True)
    if "content" in data and "reading_time_minutes" not in data:
        data["reading_time_minutes"] = calc_reading_time(data["content"])
    if data.get("is_published") and not post.published_at:
        data["published_at"] = datetime.now(timezone.utc)
    for k, v in data.items():
        setattr(post, k, v)
    await db.flush()
    await db.refresh(post)
    return post


@router.delete("/{post_id}", status_code=204)
async def delete_post(
    post_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> None:
    result = await db.execute(select(Post).where(Post.id == post_id))
    post = result.scalar_one_or_none()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    await db.delete(post)
