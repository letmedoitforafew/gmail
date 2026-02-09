from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from src.kalshi_client import OrderRequest


@dataclass(frozen=True)
class StrategyConfig:
    max_price: float = 0.3
    order_size: int = 1


class BtcMarketStrategy:
    def __init__(self, product_filter: str, config: StrategyConfig | None = None) -> None:
        self._product_filter = product_filter.lower()
        self._config = config or StrategyConfig()

    def select_markets(self, markets: list[dict[str, Any]]) -> list[dict[str, Any]]:
        filtered = []
        for market in markets:
            title = str(market.get("title", "")).lower()
            ticker = str(market.get("ticker", "")).lower()
            if self._product_filter in title or self._product_filter in ticker:
                filtered.append(market)
        return filtered

    def choose_market(self, markets: list[dict[str, Any]]) -> dict[str, Any] | None:
        if not markets:
            return None
        return max(markets, key=lambda market: market.get("volume", 0))

    def generate_orders(self, market: dict[str, Any]) -> list[OrderRequest]:
        yes_ask = market.get("yes_ask")
        if yes_ask is None:
            return []

        try:
            yes_ask_value = float(yes_ask)
        except ValueError:
            return []

        if yes_ask_value > self._config.max_price:
            return []

        return [
            OrderRequest(
                market_ticker=market.get("ticker", ""),
                side="yes",
                price=yes_ask_value,
                count=self._config.order_size,
            )
        ]
