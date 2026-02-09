import logging
import time
from datetime import datetime

from src.config import load_settings
from src.kalshi_client import KalshiClient
from src.strategy import BtcMarketStrategy


def _current_position_size(positions: list[dict]) -> int:
    size = 0
    for position in positions:
        size += int(position.get("position", 0))
    return size


def _should_halt_for_loss(daily_loss: float, max_daily_loss: float) -> bool:
    return daily_loss >= max_daily_loss


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    settings = load_settings()
    client = KalshiClient(settings)
    strategy = BtcMarketStrategy(settings.product_filter)

    daily_loss = 0.0

    logging.info("Starting Kalshi BTC bot")
    while True:
        if _should_halt_for_loss(daily_loss, settings.max_daily_loss):
            logging.warning("Daily loss limit reached. Halting trading loop.")
            break

        markets = client.list_markets()
        btc_markets = strategy.select_markets(markets)
        market = strategy.choose_market(btc_markets)

        if market is None:
            logging.info("No BTC markets found. Sleeping...")
            time.sleep(settings.poll_interval_seconds)
            continue

        orders = strategy.generate_orders(market)
        if not orders:
            logging.info("No trade signals for %s", market.get("ticker"))
            time.sleep(settings.poll_interval_seconds)
            continue

        positions = client.get_positions()
        current_position = _current_position_size(positions)

        for order in orders:
            projected_position = current_position + order.count
            if projected_position > settings.max_position_size:
                logging.info(
                    "Skipping order; projected position %s exceeds max %s",
                    projected_position,
                    settings.max_position_size,
                )
                continue

            logging.info(
                "Placing order %s for %s at %s",
                order.side,
                order.market_ticker,
                order.price,
            )
            response = client.place_order(order)
            logging.info("Order response: %s", response)

        logging.info("Loop complete at %s", datetime.utcnow().isoformat())
        time.sleep(settings.poll_interval_seconds)


if __name__ == "__main__":
    main()
