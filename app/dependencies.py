from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel

from app.settings import settings
from app.repositories.chunks import ChunkRepository
from app.services.chat import ChatService
from app.db.session import get_session


def get_chunk_repository(
    session: AsyncSession = Depends(get_session)
) -> ChunkRepository:
    return ChunkRepository(session=session)


def get_chat_service(
    session: AsyncSession = Depends(get_session),
    repository: ChunkRepository = Depends(get_chunk_repository)
) -> ChatService:
    return ChatService(session=session, repository=repository)


def get_llm() -> BaseChatModel:
    return init_chat_model(
        model=settings.CHAT_MODEL,
        model_provider=settings.CHAT_MODEL_PROVIDER,
        api_key=settings.GEMINI_API_KEY,
        timeout=20,
        max_retries=0
    )
