import os

import psycopg
from pgvector.psycopg import register_vector
from pgvector import Vector

from embedding import embed
from enums import EmbeddingTaskType


DATABASE_URL = os.getenv("DATABASE_URL")


def search(question: str, top_k: int = 3):
    with psycopg.connect(DATABASE_URL) as conn:
        register_vector(conn)

        question_vector = Vector(
            embed(
                texts=[question],
                task_type=EmbeddingTaskType.RETRIEVAL_QUERY
            )[0]
        )

        return conn.execute("""
            SELECT id, content, embedding <=> %s AS distance
            FROM chunks
            ORDER BY distance
            LIMIT %s
        """, (question_vector, top_k)
        ).fetchall()


def main():
    while True:
        question = input("Введите вопрос: ")

        for id, content, distance in search(question):
            print(f"ID: {id} | Distance: {distance:.4f}")
            print(content)
            print("---" * 50)


if __name__ == "__main__":
    main()
