from datetime import timedelta

from fastapi import APIRouter, Depends, status
from fastapi.exceptions import HTTPException
from sqlmodel.ext.asyncio.session import AsyncSession

from src.db.main import get_session

from .dependencies import AccessTokenBearer, RefreshTokenBearer
from .schemas import TokenResponse, UserCreateModel, UserLoginModel, UserModel
from .service import UserService
from .utils import create_access_token, verify_password

auth_router = APIRouter()
user_service = UserService()
access_token_bearer = AccessTokenBearer()
refresh_token_bearer = RefreshTokenBearer()

REFRESH_TOKEN_EXPIRY_DAYS = 2


@auth_router.post(
    "/signup",
    response_model=UserModel,
    status_code=status.HTTP_201_CREATED,
)
async def create_user_account(
    user_data: UserCreateModel,
    session: AsyncSession = Depends(get_session),
):
    if await user_service.user_exists(user_data.email, session):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists.",
        )

    return await user_service.create_user(user_data, session)


@auth_router.post("/login", response_model=TokenResponse)
async def login_user(
    login_data: UserLoginModel,
    session: AsyncSession = Depends(get_session),
):
    user = await user_service.get_user_by_email(login_data.email, session)

    if user is None or not verify_password(login_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    user_data = {"email": user.email, "user_uid": str(user.uid)}
    access_token = create_access_token(user_data=user_data)
    refresh_token = create_access_token(
        user_data=user_data,
        refresh=True,
        expiry=timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS),
    )

    return TokenResponse(
        message="Login successful.",
        access_token=access_token,
        refresh_token=refresh_token,
        user={"email": user.email, "uid": str(user.uid)},
    )


@auth_router.get("/me", response_model=UserModel)
async def get_current_user(
    token_details: dict = Depends(access_token_bearer),
    session: AsyncSession = Depends(get_session),
):
    user_uid = token_details["user"]["user_uid"]
    user = await user_service.get_user_by_uid(user_uid, session)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found.",
        )
    return user


@auth_router.get("/refresh_token")
async def get_new_access_token(
    token_details: dict = Depends(refresh_token_bearer),
):
    user_data = token_details["user"]
    access_token = create_access_token(user_data=user_data)
    return {"access_token": access_token}
