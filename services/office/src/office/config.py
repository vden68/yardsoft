from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    title: str = "Кабинет правления"
    allowed_roles: list[str] = ["board"]

    secret_key: str
    session_https_only: bool = False
    database_url: str

    oidc_issuer: str
    oidc_client_id: str = "office"
    oidc_client_secret: str


@lru_cache
def get_settings() -> Settings:
    return Settings()
