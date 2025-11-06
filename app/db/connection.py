import asyncpg
from app.config import settings

db_pool: asyncpg.Pool | None = None


async def connect_to_db() -> None:
    global db_pool
    db_pool = await asyncpg.create_pool(
        dsn=settings.database_url,
        min_size=1,
        max_size=5,
    )


async def close_db_connection() -> None:
    global db_pool
    if db_pool:
        await db_pool.close()


def get_db_pool() -> asyncpg.Pool:
    global db_pool
    if db_pool:
        return db_pool
