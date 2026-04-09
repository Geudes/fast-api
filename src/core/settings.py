from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseSettings):
    DATABASE_URL: str = os.environ.get(
        'DATABASE_URL',
        'sqlite+aiosqlite:///./database.db'
    )
    DATABASE_ECHO: bool = False
    SECRET_KEY: str = os.environ.get(
        'SECRET_KEY',
        'default_secret_key_asdfgfhjhgtrsdvbnghfgtrfdvbfgfd'
    )
    JWT_ALGORITHM: str = os.environ.get(
        'JWT_ALGORITHM',
        'HS256'
    )

def get_settings():
    return Settings()
