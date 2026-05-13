from dataclasses import dataclass
from dotenv import load_dotenv
from .base import getenv, ImproperlyConfigured

@dataclass
class TelegramBotConfig:
    token: str


@dataclass
class DbConfig:
    host: str
    password: str
    user: str
    database: str
    port: int = 5432

    # SQLAlchemy uchun ulanish satrini generatsiya qilish
    def construct_sqlalchemy_url(self) -> str:
        return f"postgresql+asyncpg://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"

@dataclass
class Config:
    tg_bot: TelegramBotConfig
    db: DbConfig # Baza configi qo'shildi

def load_config() -> Config:
    load_dotenv()
    return Config(
        tg_bot=TelegramBotConfig(token=getenv("BOT_TOKEN")),
        db=DbConfig(
            host=getenv("DB_HOST"),
            password=getenv("DB_PASSWORD"),
            user=getenv("DB_USER"),
            database=getenv("DB_NAME")
        )
    )
