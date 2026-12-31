from app.repositories.chunks import ChunkRepository

from langchain_google_genai import ChatGoogleGenerativeAI

from app.settings import settings
from app.ai.embedding import embed, EmbeddingTaskType


class ChatService:

    def __init__(self, repository: ChunkRepository):
        self.repository = repository

    async def search(self, question: str):
        vector = embed([question], EmbeddingTaskType.RETRIEVAL_QUERY)
        return await self.repository.search(vector[0])

    async def get_context(self, question):
        return [
            {"id": id, "content": content}
            for id, content, _ in await self.search(question)
        ]

    async def answer(self, question: str, llm: ChatGoogleGenerativeAI):
        context = await self.get_context(question)

        response = llm.invoke([
            ("system", settings.SYSTEM_PROMPT),
            ("human", f"Контекст: {context}. Вопрос: {question}")
        ])

        return response.text
