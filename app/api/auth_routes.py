from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from jose import jwt, JWTError

from app.database import SessionLocal
from app.services.user_service import UserService
from app.schemas.user_schema import (
    UserRegisterRequest, UserLoginRequest, UserResponse,
    TokenPairResponse, RefreshRequest
)
from app.utils.security import (
    create_access_token, create_refresh_token, SECRET_KEY, ALGORITHM, get_session
)

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserResponse)
async def register_user(data: UserRegisterRequest, session: AsyncSession = Depends(get_session)):
    try:
        user = await UserService.register_user(session, data.email, data.password)
        return user
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/login", response_model=TokenPairResponse)
async def login_user(data: UserLoginRequest, session: AsyncSession = Depends(get_session)):
    user = await UserService.authenticate_user(session, data.email, data.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    access_token = create_access_token({"sub": str(user.id)})
    refresh_token = create_refresh_token({"sub": str(user.id)})
    return TokenPairResponse(access_token=access_token, refresh_token=refresh_token)


@router.post("/refresh", response_model=TokenPairResponse)
async def refresh_token(data: RefreshRequest):
    try:
        payload = jwt.decode(data.refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
        if payload.get("type") != "refresh":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token type")
        user_id: str = payload.get("sub")
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

    # выдаём новые токены
    access_token = create_access_token({"sub": user_id})
    refresh_token = create_refresh_token({"sub": user_id})
    return TokenPairResponse(access_token=access_token, refresh_token=refresh_token)
