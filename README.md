# Kalshi BTC Bot (Starter)

This is a minimal Python starter for a **Kalshi BTC market trading bot**. It provides:

- A Kalshi API client wrapper (with API key auth).
- A simple BTC market selection strategy stub.
- A trade loop with basic risk controls and structured logging.

> **Important:** Never hardcode secrets. Use environment variables and a local `.env` file.

## Quickstart

1. Create and activate a virtual environment.
2. Install dependencies.
3. Create a `.env` file based on `.env.example`.
4. Run the bot.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m src.trade_bot
```

## Streamlit UI

You can run a simple Streamlit UI to inspect BTC markets and preview orders without placing trades.

```bash
streamlit run src/ui_app.py
```

## Configuration

See `.env.example` for all required environment variables.

## Files

- `src/config.py` — loads environment configuration.
- `src/kalshi_client.py` — API wrapper.
- `src/strategy.py` — market selection + order generation.
- `src/trade_bot.py` — trade loop entrypoint.
- `src/ui_app.py` — Streamlit UI for inspecting markets and signals.

## Safety & Risk

This starter includes conservative defaults (max position size and max daily loss). You should review and adjust the strategy and risk controls before trading real money.
