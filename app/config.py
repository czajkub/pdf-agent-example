from functools import lru_cache

from dotenv import find_dotenv
from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=find_dotenv(usecwd=True),
        env_file_encoding="utf-8",
        extra="ignore",
        # default env_file solution search .env every time BaseSettings is instantiated
        # dotenv search .env when module is imported, without usecwd it starts from the file it was called
    )

    # API SETTINGS
    api_name: str = f"epstein-agent API"
    api_v1: str = "/api/v1"
    api_latest: str = api_v1
    paging_limit: int = 100


    # AGENT SETTINGS
    debug_mode: bool = False
    api_key: str
    ai_provider: str = "openai"
    model: str = "gpt-4o"
    mcp_urls: list[str] = ["http://127.0.0.1:8000/mcp"]
    mcp_enabled: bool = True
    timeout: int = 360
    default_language: str = "english"

    max_output_tokens: int | None = None
    max_input_tokens: int | None = None
    max_requests: int | None = None

    @field_validator('mcp_urls', mode='before')
    @classmethod
    def parse_mcp_urls(cls, v):
        """Parse MCP URLs from environment variable (comma-separated string or list)."""
        if isinstance(v, str):
            return [url.strip() for url in v.split(',') if url.strip()]
        return v


    # 0. pytest ini_options
    # 1. environment variables
    # 2. .env
    # 3. default values in pydantic settings


@lru_cache()
def _get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]


settings = _get_settings()
