from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.db.connection import connect_to_db, close_db_connection
from app.db.initial_tables import run_migrations
from app.api.v1 import observations


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        await connect_to_db()
        await run_migrations()
        yield
    finally:
        await close_db_connection()


app = FastAPI(lifespan=lifespan)
app.include_router(observations.router, prefix="/api/v1")


# @app.on_event("startup")
# async def on_startup():
#     await connect_to_db()
#     await run_migrations()
#
#
# @app.on_event("shutdown")
# async def on_shutdown():
#     await close_db_connection()


@app.get("/")
async def root():
    return {"App is running"}
