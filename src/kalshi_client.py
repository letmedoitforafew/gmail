from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests

from src.config import Settings


@dataclass
class OrderRequest:
    market_ticker: str
    side: str
    price: float
    count: int


class KalshiClient:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._session = requests.Session()

    def _headers(self) -> dict[str, str]:
        api_key = self._settings.api_key
        if self._settings.api_key_prefix:
            api_key = f"{self._settings.api_key_prefix} {api_key}"
        return {
            self._settings.api_key_header: api_key,
            "Content-Type": "application/json",
        }

    def _request(self, method: str, path: str, params: dict[str, Any] | None = None,
                 json: dict[str, Any] | None = None) -> dict[str, Any]:
        url = f"{self._settings.base_url.rstrip('/')}/{path.lstrip('/')}"
        response = self._session.request(
            method=method,
            url=url,
            headers=self._headers(),
            params=params,
            json=json,
            timeout=20,
        )
        response.raise_for_status()
        return response.json()

    def list_markets(self, status: str = "open", limit: int = 100) -> list[dict[str, Any]]:
        payload = self._request("GET", "/markets", params={"status": status, "limit": limit})
        return payload.get("markets", [])

    def get_market(self, ticker: str) -> dict[str, Any]:
        return self._request("GET", f"/markets/{ticker}")

    def place_order(self, order: OrderRequest) -> dict[str, Any]:
        data = {
            "market_ticker": order.market_ticker,
            "side": order.side,
            "price": order.price,
            "count": order.count,
        }
        return self._request("POST", "/orders", json=data)

    def get_positions(self) -> list[dict[str, Any]]:
        payload = self._request("GET", "/portfolio/positions")
        return payload.get("positions", [])
