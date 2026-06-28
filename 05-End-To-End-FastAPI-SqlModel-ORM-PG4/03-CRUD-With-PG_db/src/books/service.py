from datetime import datetime

from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio.session import AsyncSession

from src.books.models import Book
from src.books.schemas import BookCreateModel, UpdateBook


class BookService:
    async def get_all_books(self, session: AsyncSession) -> list[Book]:
        stmt = select(Book).order_by(desc(Book.created_at))
        result = await session.execute(stmt)
        return result.scalars().all()

    async def get_book(self, book_uid: str, session: AsyncSession) -> Book | None:
        stmt = select(Book).where(Book.uid == book_uid)
        result = await session.execute(stmt)
        return result.scalars().first()

    async def create_book(
        self, book_data: BookCreateModel, session: AsyncSession
    ) -> Book:
        book_data_dict = book_data.model_dump()
        new_book = Book(**book_data_dict)
        new_book.publish_date = datetime.strptime(
            book_data_dict["publish_date"], "%Y-%m-%d"
        ).date()
        session.add(new_book)
        await session.commit()
        await session.refresh(new_book)
        return new_book

    async def update_book(
        self, book_uid: str, update_data: UpdateBook, session: AsyncSession
    ) -> Book | None:
        book_to_update = await self.get_book(book_uid, session)
        if book_to_update is None:
            return None

        for key, value in update_data.model_dump(exclude_unset=True).items():
            setattr(book_to_update, key, value)

        await session.commit()
        await session.refresh(book_to_update)
        return book_to_update

    async def delete_book(self, book_uid: str, session: AsyncSession) -> dict | None:
        book_to_delete = await self.get_book(book_uid, session)
        if book_to_delete is None:
            return None

        await session.delete(book_to_delete)
        await session.commit()
        return {}
