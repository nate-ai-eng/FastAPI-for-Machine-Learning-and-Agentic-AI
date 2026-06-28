import uuid
from datetime import date, datetime

from pydantic import BaseModel


class BookSchema(BaseModel):
    uid: uuid.UUID
    title: str
    author: str
    publisher: str
    publish_date: date
    page_count: int
    language: str
    created_at: datetime
    update_at: datetime


class BookCreateModel(BaseModel):
    title: str
    author: str
    publisher: str
    publish_date: str
    page_count: int
    language: str


class UpdateBook(BaseModel):
    title: str | None = None
    author: str | None = None
    publisher: str | None = None
    page_count: int | None = None
    language: str | None = None


class PaginatedBooks(BaseModel):
    items: list[BookSchema]
    total: int
    skip: int
    limit: int
