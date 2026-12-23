from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent

_base_config = SettingsConfigDict(
    env_file=BASE_DIR / ".env",
    env_ignore_empty=True,
    extra="ignore",
  )

class DatabaseSettings(BaseSettings):
  POSTGRES_USER: str
  POSTGRES_PASSWORD: str
  POSTGRES_SERVER: str
  POSTGRES_PORT: str
  POSTGRES_DB: str
  REDIS_URL: str

  @property
  def POSTGRES_URL(self) -> str:
    # postgresql + asyncpg driver (pip install asyncpg)
    return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

  model_config = _base_config


class SecuritySettings(BaseSettings):
  JWT_SECRET:str
  JWT_ALGORITHM:str

  model_config = _base_config

db_settings = DatabaseSettings()
security_settings = SecuritySettings()
