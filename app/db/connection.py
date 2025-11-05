import asyncpg
from app.config import settings

db_pool: asyncpg.Pool | None = None


async def connect_to_db():
    global db_pool
    db_pool = await asyncpg.create_pool(
        dsn=settings.database_url,
        min_size=1,
        max_size=5,
    )


async def close_db_connection():
    global db_pool
    if db_pool:
        await db_pool.close()
