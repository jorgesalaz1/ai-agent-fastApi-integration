from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import create_engine
from collections.abc import Generator
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session



class Setting(BaseSettings):
    DB_HOST: str
    DB_PORT: str
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding= "utf8")

settings = Setting()

DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{settings.DB_USER}:{settings.DB_PASSWORD}"
    f"@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"
)

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(bind = engine, autoflush=False, autocommit=False)

class Base(DeclarativeBase):
    pass

def get_db() -> Generator[Session,None, None]:
        db=SessionLocal()
        try:
            yield db
        finally:
            db.close()


