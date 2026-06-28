import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.books.routes import book_router
from src.db.main import init_db

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting application")
    await init_db()
    yield
    logger.info("Shutting down application")


app = FastAPI(
    title="Book Service API",
    description="Book management REST API backed by PostgreSQL.",
    lifespan=lifespan,
)

app.include_router(book_router, tags=["books"])
