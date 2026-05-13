import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, ForeignKey, text, update, select
from sqlalchemy.orm import relationship
from .base import Base
from .users_db import User  # User modelini bog'liqlik uchun chaqiramiz


class Habit(Base):
    __tablename__ = "habits"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id", on_delete="CASCADE"))
    title = Column(String(255), nullable=False)
    habit_type = Column(String(50))  # 'good', 'reduce', 'delete'

    reminder_interval = Column(Integer, default=24)
    last_check_in = Column(DateTime(timezone=True))

    current_streak = Column(Integer, default=0)
    total_days = Column(Integer, default=0)
    start_date = Column(Date, default=datetime.date.today)

    is_completed = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=text("now()"))

    owner = relationship("User", back_populates="habits")


class HabitCommands:
    def __init__(self, session):
        self.session = session

    async def add_habit(self, user_id: int, title: str, habit_type: str, interval: int = 24):
        # Odat qo'shish
        new_habit = Habit(
            user_id=user_id,
            title=title,
            habit_type=habit_type,
            reminder_interval=interval
        )
        self.session.add(new_habit)

        # User jadvalidagi counterlarni oshirish
        column = {
            'good': User.good_habits_count,
            'reduce': User.reduce_habits_count,
            'delete': User.delete_habits_count
        }.get(habit_type)

        if column:
            await self.session.execute(
                update(User).where(User.id == user_id).values({column: column + 1})
            )

        await self.session.commit()
        return new_habit

    async def perform_check_in(self, habit_id: int):
        """Asosiy iroda testi: streakni yangilash"""
        result = await self.session.execute(select(Habit).where(Habit.id == habit_id))
        habit = result.scalar_one_or_none()

        if habit:
            habit.current_streak += 1
            habit.total_days += 1
            habit.last_check_in = datetime.datetime.now(datetime.timezone.utc)

            # 99 kunlik faza tugashi
            if habit.current_streak >= 99:
                habit.is_completed = True

            await self.session.commit()
            return habit