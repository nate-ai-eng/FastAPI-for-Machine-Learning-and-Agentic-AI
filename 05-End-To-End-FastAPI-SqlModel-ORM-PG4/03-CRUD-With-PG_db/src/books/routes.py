from fastapi import APIRouter, Depends, Query, status
from fastapi.exceptions import HTTPException
from sqlmodel.ext.asyncio.session import AsyncSession

from src.auth.dependencies import AccessTokenBearer
from src.db.main import get_session

from .models import Book
from .schemas import BookCreateModel, BookSchema, PaginatedBooks, UpdateBook
from .service import BookService

book_router = APIRouter()
book_service = BookService()
access_token_bearer = AccessTokenBearer()


@book_router.get("/", status_code=status.HTTP_200_OK)
def home():
    return {"message": "Welcome to the Book Review API"}


@book_router.get("/all", response_model=PaginatedBooks)
async def get_all_books(
    session: AsyncSession = Depends(get_session),
    _user_details: dict = Depends(access_token_bearer),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    title: str | None = Query(default=None, min_length=1),
):
    books, total = await book_service.get_books(
        session, skip=skip, limit=limit, title=title
    )
    return PaginatedBooks(items=books, total=total, skip=skip, limit=limit)


@book_router.post("/", status_code=status.HTTP_201_CREATED, response_model=Book)
async def create_a_book(
    book_data: BookCreateModel,
    session: AsyncSession = Depends(get_session),
    _user_details: dict = Depends(access_token_bearer),
):
    return await book_service.create_book(book_data, session)


@book_router.get("/{book_uid}", response_model=BookSchema)
async def get_book(
    book_uid: str,
    session: AsyncSession = Depends(get_session),
    _user_details: dict = Depends(access_token_bearer),
):
    book = await book_service.get_book(book_uid, session)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found.",
        )
    return book


@book_router.patch("/{book_uid}", response_model=Book)
async def update_book(
    book_uid: str,
    book_update_data: UpdateBook,
    session: AsyncSession = Depends(get_session),
    _user_details: dict = Depends(access_token_bearer),
):
    updated_book = await book_service.update_book(book_uid, book_update_data, session)
    if updated_book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book not found with id: {book_uid}",
        )
    return updated_book


@book_router.delete("/{book_uid}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
    book_uid: str,
    session: AsyncSession = Depends(get_session),
    _user_details: dict = Depends(access_token_bearer),
):
    deleted = await book_service.delete_book(book_uid, session)
    if deleted is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found.",
        )
