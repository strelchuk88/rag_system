from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.models import Chunk


class ChunkRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def search(self, vector: list[float], top_k: int = 3):
        distance = Chunk.embedding.cosine_distance(vector)

        stmt = (
            select(
                Chunk.id,
                Chunk.content,
                distance.label("distance")
            )
            .order_by(distance)
            .limit(top_k)
        )
        result = await self.session.execute(stmt)
        return result.all()
