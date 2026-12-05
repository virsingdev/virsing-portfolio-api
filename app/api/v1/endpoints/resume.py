from typing import Annotated, List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_active_superuser
from app.core.database import get_db
from app.models.education import Education
from app.models.experience import Experience
from app.models.skill import Skill
from app.models.user import User
from app.schemas.education import EducationCreate, EducationOut, EducationUpdate
from app.schemas.experience import ExperienceCreate, ExperienceOut, ExperienceUpdate
from app.schemas.skill import SkillCreate, SkillOut, SkillUpdate

router = APIRouter(tags=["resume"])


# ---------- Experience ----------
@router.get("/experience", response_model=List[ExperienceOut])
async def list_experience(db: Annotated[AsyncSession, Depends(get_db)]) -> List[Experience]:
    result = await db.execute(
        select(Experience).order_by(Experience.display_order.asc(), Experience.start_date.desc())
    )
    return list(result.scalars().all())


@router.post("/experience", response_model=ExperienceOut, status_code=201)
async def create_experience(
    payload: ExperienceCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> Experience:
    item = Experience(**payload.model_dump())
    db.add(item)
    await db.flush()
    await db.refresh(item)
    return item


@router.put("/experience/{item_id}", response_model=ExperienceOut)
async def update_experience(
    item_id: int,
    payload: ExperienceUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> Experience:
    result = await db.execute(select(Experience).where(Experience.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(404, "Not found")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    await db.flush()
    await db.refresh(item)
    return item


@router.delete("/experience/{item_id}", status_code=204)
async def delete_experience(
    item_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> None:
    result = await db.execute(select(Experience).where(Experience.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(404, "Not found")
    await db.delete(item)


# ---------- Education ----------
@router.get("/education", response_model=List[EducationOut])
async def list_education(db: Annotated[AsyncSession, Depends(get_db)]) -> List[Education]:
    result = await db.execute(
        select(Education).order_by(Education.display_order.asc())
    )
    return list(result.scalars().all())


@router.post("/education", response_model=EducationOut, status_code=201)
async def create_education(
    payload: EducationCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> Education:
    item = Education(**payload.model_dump())
    db.add(item)
    await db.flush()
    await db.refresh(item)
    return item


@router.put("/education/{item_id}", response_model=EducationOut)
async def update_education(
    item_id: int,
    payload: EducationUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> Education:
    result = await db.execute(select(Education).where(Education.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(404, "Not found")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    await db.flush()
    await db.refresh(item)
    return item


@router.delete("/education/{item_id}", status_code=204)
async def delete_education(
    item_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> None:
    result = await db.execute(select(Education).where(Education.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(404, "Not found")
    await db.delete(item)


# ---------- Skills ----------
@router.get("/skills", response_model=List[SkillOut])
async def list_skills(db: Annotated[AsyncSession, Depends(get_db)]) -> List[Skill]:
    result = await db.execute(
        select(Skill).order_by(Skill.category, Skill.display_order.asc())
    )
    return list(result.scalars().all())


@router.post("/skills", response_model=SkillOut, status_code=201)
async def create_skill(
    payload: SkillCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> Skill:
    item = Skill(**payload.model_dump())
    db.add(item)
    await db.flush()
    await db.refresh(item)
    return item


@router.put("/skills/{item_id}", response_model=SkillOut)
async def update_skill(
    item_id: int,
    payload: SkillUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> Skill:
    result = await db.execute(select(Skill).where(Skill.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(404, "Not found")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    await db.flush()
    await db.refresh(item)
    return item


@router.delete("/skills/{item_id}", status_code=204)
async def delete_skill(
    item_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> None:
    result = await db.execute(select(Skill).where(Skill.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(404, "Not found")
    await db.delete(item)
