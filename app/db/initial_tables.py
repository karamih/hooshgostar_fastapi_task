from pathlib import Path
from app.db.connection import get_db_pool

MIGRATIONS = ("observations.sql",)


async def run_migrations(migrations_dir=None) -> None:
    pool = get_db_pool()
    if migrations_dir is None:
        migrations_dir = Path(__file__).parent

    for name in MIGRATIONS:
        sql_path = migrations_dir / name
        if sql_path.exists():
            sql = sql_path.read_text()
            async with pool.acquire() as conn:
                await conn.execute(sql)
