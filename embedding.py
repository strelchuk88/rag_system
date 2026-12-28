import os

from dotenv import load_dotenv
from google import genai

from enums import EmbeddingTaskType

load_dotenv()

EMBEDDING_MODEL = "gemini-embedding-001"
DIMENSIONS = 768


def embed(texts: list[str], task_type: EmbeddingTaskType) -> list[list[float]]:
    with genai.Client(api_key=os.getenv("GEMINI_API_KEY")) as client:
        response = client.models.embed_content(
            model=EMBEDDING_MODEL,
            contents=texts,
            config=genai.types.EmbedContentConfig(
                task_type=task_type,
                output_dimansionality=DIMENSIONS,
            ),
        )

    return [embedding.values for embedding in response.embeddings]
