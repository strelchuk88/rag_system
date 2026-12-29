import os
from pathlib import Path

import psycopg
from pgvector.psycopg import register_vector
from pgvector import Vector
from dotenv import load_dotenv

from embedding import embed
from enums import EmbeddingTaskType

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
DATABASE_URL = os.getenv("DATABASE_URL")


def index_document():
    paths = (BASE_DIR / "docs").glob("*")
    doc_texts = [path.read_text() for path in paths]

    with psycopg.connect(DATABASE_URL) as conn:
        conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS chunks (
                id SERIAL PRIMARY KEY,
                content TEXT NOT NULL,
                embedding vector(768) NOT NULL
            )
        """)
        register_vector(conn)

        vectors = embed(
            texts=doc_texts,
            task_type=EmbeddingTaskType.RETRIEVAL_DOCUMENT
        )

        for text, vector in zip(doc_texts, vectors):
            conn.execute(
                """
                    INSERT INTO chunks (content, embedding)
                    VALUES (%s, %s)
                """, (text, Vector(vector))
            )


if __name__ == "__main__":
    index_document()
    print("Документы проиндексированы")
