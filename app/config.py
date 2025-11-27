import os
from pydantic_settings import BaseSettings
from app.models import Base

class Settings(BaseSettings):
    DB_URL: str = os.getenv(
        "DB_URL",
        "postgresql+asyncpg://postgres:admin@db:5432/appdb"
    )

settings = Settings()
Base = Base
