import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    api_key: str
    base_url: str
    product_filter: str
    api_key_header: str
    api_key_prefix: str
    max_position_size: int
    max_daily_loss: float
    poll_interval_seconds: int



def _get_env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if value is None or value == "":
        raise ValueError(f"Missing required environment variable: {name}")
    return value



def load_settings() -> Settings:
    return Settings(
        api_key=_get_env("KALSHI_API_KEY"),
        base_url=_get_env("KALSHI_BASE_URL", "https://trading-api.kalshi.com"),
        product_filter=_get_env("KALSHI_PRODUCT_FILTER", "BTC"),
        api_key_header=_get_env("KALSHI_API_KEY_HEADER", "Authorization"),
        api_key_prefix=_get_env("KALSHI_API_KEY_PREFIX", "Bearer"),
        max_position_size=int(_get_env("MAX_POSITION_SIZE", "5")),
        max_daily_loss=float(_get_env("MAX_DAILY_LOSS", "100")),
        poll_interval_seconds=int(_get_env("POLL_INTERVAL_SECONDS", "20")),
    )
