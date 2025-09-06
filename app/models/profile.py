from sqlalchemy import Column, String, BigInteger, Date, Enum, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base
import enum


class GenderEnum(str, enum.Enum):
    male = "male"
    female = "female"
    other = "other"


class Profile(Base):
    __tablename__ = "profiles"

    user_id = Column(BigInteger, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    gender = Column(Enum(GenderEnum), default=GenderEnum.other)
    birth_date = Column(Date, nullable=True)
    bio = Column(Text, nullable=True)

    # связь с пользователем
    user = relationship("User", back_populates="profile")
