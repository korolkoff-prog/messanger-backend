from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.profile_repository import ProfileRepository
from app.models.profile import Profile


class ProfileService:

    @staticmethod
    async def create_profile(session: AsyncSession, user_id: int, first_name: str, last_name: str) -> Profile:
        return await ProfileRepository.create(session, user_id, first_name, last_name)

    @staticmethod
    async def get_profile(session: AsyncSession, user_id: int) -> Profile | None:
        return await ProfileRepository.get_by_user_id(session, user_id)

    @staticmethod
    async def update_profile(session: AsyncSession, user_id: int, **kwargs) -> Profile | None:
        profile = await ProfileRepository.get_by_user_id(session, user_id)
        if not profile:
            return None
        return await ProfileRepository.update(session, profile, **kwargs)

    @staticmethod
    async def delete_profile(session: AsyncSession, user_id: int) -> None:
        profile = await ProfileRepository.get_by_user_id(session, user_id)
        if profile:
            await ProfileRepository.delete(session, profile)
