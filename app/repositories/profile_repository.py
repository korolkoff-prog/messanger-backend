from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.profile import Profile


class ProfileRepository:

    @staticmethod
    async def get_by_user_id(session: AsyncSession, user_id: int) -> Profile | None:
        result = await session.execute(select(Profile).where(Profile.user_id == user_id))
        return result.scalars().first()

    @staticmethod
    async def create(session: AsyncSession, user_id: int, first_name: str, last_name: str) -> Profile:
        profile = Profile(user_id=user_id, first_name=first_name, last_name=last_name)
        session.add(profile)
        await session.commit()
        await session.refresh(profile)
        return profile

    @staticmethod
    async def update(session: AsyncSession, profile: Profile, **kwargs) -> Profile:
        for key, value in kwargs.items():
            setattr(profile, key, value)
        session.add(profile)
        await session.commit()
        await session.refresh(profile)
        return profile

    @staticmethod
    async def delete(session: AsyncSession, profile: Profile) -> None:
        await session.delete(profile)
        await session.commit()
