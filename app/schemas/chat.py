from typing import TypeVar, Generic

from pydantic import BaseModel

T = TypeVar("T")


class BaseResponse(BaseModel, Generic[T]):
    message: str
    data: T | None = None
    success: bool


class ChatRequestSchema(BaseModel):
    question: str


class ChatResponseSchema(BaseModel):
    result: str
