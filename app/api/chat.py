from fastapi import APIRouter, Depends
from langchain_google_genai import ChatGoogleGenerativeAI

from app.schemas.chat import BaseResponse, ChatRequestSchema, ChatResponseSchema
from app.dependencies import get_llm, get_chat_service
from app.services.chat import ChatService

router = APIRouter(prefix="/api/chat", tags=["Chat"])


@router.post(
    path="/ask",
    summary="Получить ответ на вопрос",
    response_model=BaseResponse[ChatResponseSchema]
)
async def ask(
    data: ChatRequestSchema,
    llm: ChatGoogleGenerativeAI = Depends(get_llm),
    service: ChatService = Depends(get_chat_service)
):
    result = await service.answer(data.question, llm)

    return BaseResponse(
        message="success",
        data=ChatResponseSchema(result=result),
        success=True
    )


@router.post(
    path="/index-document",
    summary="Индексация документов",
    response_model=BaseResponse
)
async def index_document(service: ChatService = Depends(get_chat_service)):
    await service.index_document()
    return BaseResponse(
        message="The documents have been indexed",
        success=True
    )
