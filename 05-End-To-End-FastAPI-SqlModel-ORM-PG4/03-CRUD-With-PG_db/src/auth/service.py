import uuid

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from .models import User
from .schemas import UserCreateModel
from .utils import generate_password_hash


class UserService:
    async def get_user_by_uid(self, uid: str, session: AsyncSession) -> User | None:
        stmt = select(User).where(User.uid == uuid.UUID(uid))
        result = await session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_user_by_email(self, email: str, session: AsyncSession) -> User | None:
        stmt = select(User).where(User.email == email)
        result = await session.execute(stmt)
        return result.scalar_one_or_none()

    async def user_exists(self, email: str, session: AsyncSession) -> bool:
        user = await self.get_user_by_email(email=email, session=session)
        return user is not None

    async def create_user(
        self, user_data: UserCreateModel, session: AsyncSession
    ) -> User:
        user_data_dict = user_data.model_dump()
        new_user = User(**user_data_dict)
        new_user.password_hash = generate_password_hash(user_data_dict["password"])
        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)
        return new_user
