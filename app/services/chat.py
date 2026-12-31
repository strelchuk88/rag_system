from app.repositories.chunks import ChunkRepository

from sqlalchemy.ext.asyncio import AsyncSession
from langchain_google_genai import ChatGoogleGenerativeAI

from app.settings import settings, BASE_DIR
from app.ai.embedding import embed, EmbeddingTaskType


class ChatService:

    def __init__(self, session: AsyncSession, repository: ChunkRepository):
        self.session = session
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

    async def index_document(self):
        paths = (BASE_DIR / "docs").glob("*")
        doc_texts = [path.read_text() for path in paths]

        vectors = embed(
            texts=doc_texts,
            task_type=EmbeddingTaskType.RETRIEVAL_DOCUMENT
        )

        result = await self.repository.add_chunks(doc_texts, vectors)
        await self.session.commit()
        return result
