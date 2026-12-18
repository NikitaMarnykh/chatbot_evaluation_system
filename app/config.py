from functools import lru_cache
from pathlib import Path

from pydantic import Field, HttpUrl, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """Настройки приложения."""

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
        frozen=True,
    )

    llm_api_key: SecretStr = Field(description="API-ключ провайдера языковой модели.")
    llm_base_url: HttpUrl = Field(description="Базовый URL API провайдера языковой модели.")
    llm_model: str = Field(min_length=1, description="Идентификатор языковой модели.")

    policy_extraction_temperature: float = Field(
        default=0.1,
        ge=0.0,
        le=2.0,
        description="Температура генерации для извлечения правил.",
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """
    Загружает и кеширует настройки приложения.

    :return: Экземпляр настроек приложения.
    """
    return Settings()