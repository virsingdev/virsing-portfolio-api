from typing import Annotated, List

from fastapi import APIRouter, Depends, HTTPException, Request, status
from slowapi import Limiter
from slowapi.util import get_remote_address
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_active_superuser
from app.core.config import get_settings
from app.core.database import get_db
from app.models.message import Message
from app.models.user import User
from app.schemas.message import MessageCreate, MessageOut

router = APIRouter(tags=["contact"])
settings = get_settings()
limiter = Limiter(key_func=get_remote_address)


@router.post("/contact", response_model=MessageOut, status_code=201)
@limiter.limit(settings.CONTACT_RATE_LIMIT)
async def submit_contact(
    request: Request,
    payload: MessageCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Message:
    message = Message(**payload.model_dump())
    db.add(message)
    await db.flush()
    await db.refresh(message)
    return message


@router.get("/messages", response_model=List[MessageOut])
async def list_messages(
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
    archived: bool = False,
) -> List[Message]:
    query = (
        select(Message)
        .where(Message.is_archived.is_(archived))
        .order_by(Message.created_at.desc())
    )
    result = await db.execute(query)
    return list(result.scalars().all())


@router.patch("/messages/{message_id}/read", response_model=MessageOut)
async def mark_read(
    message_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> Message:
    result = await db.execute(select(Message).where(Message.id == message_id))
    msg = result.scalar_one_or_none()
    if not msg:
        raise HTTPException(404, "Message not found")
    msg.is_read = True
    await db.flush()
    await db.refresh(msg)
    return msg


@router.patch("/messages/{message_id}/archive", response_model=MessageOut)
async def archive_message(
    message_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    _: Annotated[User, Depends(get_current_active_superuser)],
) -> Message:
    result = await db.execute(select(Message).where(Message.id == message_id))
    msg = result.scalar_one_or_none()
    if not msg:
        raise HTTPException(404, "Message not found")
    msg.is_archived = True
    await db.flush()
    await db.refresh(msg)
    return msg
