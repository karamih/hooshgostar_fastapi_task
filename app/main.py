from fastapi import FastAPI
from app.db.connection import connect_to_db, close_db_connection

app = FastAPI()


@app.on_event("startup")
async def on_startup():
    await connect_to_db()


@app.on_event("shutdown")
async def on_shutdown():
    await close_db_connection()


@app.get("/")
async def root():
    return {"App is running"}
