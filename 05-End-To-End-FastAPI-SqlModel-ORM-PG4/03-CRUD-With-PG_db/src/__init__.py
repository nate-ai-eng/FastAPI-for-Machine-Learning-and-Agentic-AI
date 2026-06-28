import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.auth.routes import auth_router
from src.books.routes import book_router
from src.db.main import init_db

logger = logging.getLogger(__name__)

VERSION = "v1"


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting application")
    await init_db()
    yield
    logger.info("Shutting down application")


app = FastAPI(
    title="Book Review API",
    version=VERSION,
    lifespan=lifespan,
    description="REST API for book management with JWT authentication.",
)


@app.get("/", tags=["system"])
def root():
    return {
        "name": "Book Review API",
        "version": VERSION,
        "docs": "/docs",
    }


@app.get("/health", tags=["system"])
def health_check():
    return {"status": "ok"}


app.include_router(book_router, prefix=f"/api/{VERSION}/books", tags=["books"])
app.include_router(auth_router, prefix=f"/api/{VERSION}/auth", tags=["auth"])
