from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.logger import logger
from app.db.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application is starting...")

    yield

    logger.info("Application is shutting down...")

    await engine.dispose()


app = FastAPI(
    title="FastAPI Template",
    lifespan=lifespan,
)


@app.get("/")
async def root():
    logger.info("Root endpoint accessed")
    return {"message": "Welcome to FastAPI Template"}