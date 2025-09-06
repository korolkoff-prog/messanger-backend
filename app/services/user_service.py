from sqlalchemy.ext.asyncio import AsyncSession
from passlib.context import CryptContext
from app.repositories.user_repository import UserRepository
from app.models.user import User

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserService:

    @staticmethod
    def hash_password(password: str) -> str:
        return pwd_context.hash(password)

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)

    @staticmethod
    async def register_user(session: AsyncSession, email: str, password: str) -> User:
        password_hash = UserService.hash_password(password)
        user = await UserRepository.create(session, email, password_hash)
        return user

    @staticmethod
    async def authenticate_user(session: AsyncSession, email: str, password: str) -> User | None:
        user = await UserRepository.get_by_email(session, email)
        if not user:
            return None
        if not UserService.verify_password(password, user.password):
            return None
        await UserRepository.update_last_login(session, user)
        return user

    @staticmethod
    async def get_user_by_id(session: AsyncSession, user_id: int) -> User | None:
        return await UserRepository.get_by_id(session, user_id)

    @staticmethod
    async def delete_user(session: AsyncSession, user_id: int) -> None:
        user = await UserRepository.get_by_id(session, user_id)
        if user:
            await UserRepository.delete(session, user)
