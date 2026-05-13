from sqlalchemy import BigInteger, Column, Integer, String, Boolean, DateTime, text
from sqlalchemy.orm import relationship
from .base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(BigInteger, primary_key=True)  # Telegram ID
    first_name = Column(String(255))
    last_name = Column(String(255))
    username = Column(String(255))

    good_habits_count = Column(Integer, default=0)
    reduce_habits_count = Column(Integer, default=0)
    delete_habits_count = Column(Integer, default=0)

    created_at = Column(DateTime(timezone=True), server_default=text("now()"))
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)

    # Odatlar bilan bog'liqlik (Habit modeliga havola)
    habits = relationship("Habit", back_populates="owner", cascade="all, delete-orphan")

# User amallari (UserCommands yoki shunga o'xshash)