from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from langchain_google_genai import ChatGoogleGenerativeAI

from app.settings import settings
from app.repositories.chunks import ChunkRepository
from app.services.chat import ChatService
from app.db.session import get_session


def get_chunk_repository(
    session: AsyncSession = Depends(get_session)
):
    return ChunkRepository(session=session)


def get_chat_service(
    session: AsyncSession = Depends(get_session),
    repository: ChunkRepository = Depends(get_chunk_repository)
):
    return ChatService(session=session, repository=repository)


def get_llm():
    return ChatGoogleGenerativeAI(
        model=settings.CHAT_MODEL,
        api_key=settings.GEMINI_API_KEY,
        timeout=20,
        max_retries=0
    )
