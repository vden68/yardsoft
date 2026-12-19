from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    title: str = "Посёлок"
    description: str = "Официальный сайт посёлка: новости, инфраструктура, участки в продаже."

    database_url: str

    # Canonical public address used in sitemap.xml and <link rel="canonical">.
    public_url: str
    # Resident cabinet, linked from the "Войти" button.
    home_url: str
    # Off everywhere except production, so test stands do not get indexed.
    allow_indexing: bool = False


@lru_cache
def get_settings() -> Settings:
    return Settings()
