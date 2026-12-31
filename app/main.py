from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.db_helper import db_helper
from app.api import chat


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await db_helper.dispose()


def create_app():
    app = FastAPI(
        debug=True,
        docs_url="/swagger",
        title="Rag Service",
        lifespan=lifespan
    )
    app.include_router(chat.router)
    return app
