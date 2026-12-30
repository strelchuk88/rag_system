from google import genai

from enum import StrEnum
from app.settings import settings


class EmbeddingTaskType(StrEnum):
    RETRIEVAL_DOCUMENT = "RETRIEVAL_DOCUMENT"
    RETRIEVAL_QUERY = "RETRIEVAL_QUERY"


def embed(texts: list[str], task_type: EmbeddingTaskType) -> list[list[float]]:
    with genai.Client(api_key=settings.GEMINI_API_KEY) as client:
        response = client.models.embed_content(
            model=settings.EMBEDDING_MODEL,
            contents=texts,
            config=genai.types.EmbedContentConfig(
                task_type=task_type,
                output_dimensionality=settings.DIMENSIONS,
            ),
        )

    return [embedding.values for embedding in response.embeddings]
