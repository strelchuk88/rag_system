from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.chunks import ChunkRepository
from app.services.chat import ChatService
from app.db.session import get_session


def get_chunk_repository(
    session: AsyncSession = Depends(get_session)
):
    return ChunkRepository(session=session)


def get_chat_service(
    repository: ChunkRepository = Depends(get_chunk_repository)
):
    return ChatService(repository=repository)
