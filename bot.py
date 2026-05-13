import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from config.config import Config, load_config
from src.handlers.users import start
from database.base import Base
# Jadvallarni tanib olishi uchun modellarni import qilamiz
from database.users_db import User
from database.habits_db import Habit

logger = logging.getLogger(__name__)


async def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(filename)s:%(lineno)d #%(levelname)-8s "
               "[%(asctime)s] - %(name)s - %(message)s",
    )

    logger.info("Starting bot")

    config: Config = load_config()

    # 1. Engine yaratish (Config ichidagi URL orqali)
    engine = create_async_engine(
        config.db.construct_sqlalchemy_url(),
        echo=False  # SQL loglarini ko'rmoqchi bo'lsangiz True qiling
    )

    # 2. SessionMaker yaratish
    session_maker = async_sessionmaker(engine, expire_on_commit=False)

    # 3. Jadvallarni avtomatik yaratish (import qilingan modellarni bazada shakllantiradi)
    async with engine.begin() as conn:
        # User va Habit jadvallari mana shu yerda yaratiladi
        await conn.run_sync(Base.metadata.create_all)

    default_props = DefaultBotProperties(parse_mode="HTML")
    bot: Bot = Bot(token=config.tg_bot.token, default=default_props)

    dp: Dispatcher = Dispatcher()

    # Session_maker-ni hamma handlerlar ishlata olishi uchun dp ga ulaymiz
    dp["session_maker"] = session_maker

    dp.include_router(start.router)

    await bot.delete_webhook(drop_pending_updates=True)

    try:
        await dp.start_polling(bot)
    finally:
        await engine.dispose()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot stopped")