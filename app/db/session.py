from app.db.db_helper import db_helper


async def get_session():
    async for session in db_helper.session_getter():
        yield session
