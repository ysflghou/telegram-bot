# AGENTS.md

## Cursor Cloud specific instructions

### Project overview

A Python Telegram bot (`main.py`) using `python-telegram-bot` v22+ (async API).
The bot echoes messages, capitalizes text via `/caps`, and supports inline queries.

### Running the bot

The bot requires a **Telegram Bot API token**. Provide it via either:

1. Environment variable: `export TELEGRAM_BOT_TOKEN=<your-token>`
2. A `config.ini` file in the repo root (gitignored):
   ```ini
   [DEFAULT]
   API_TOKEN = <your-token>
   ```

Start the bot: `python3 main.py`

### Lint

```
flake8 main.py
```

### Tests

```
python3 -m pytest test_main.py -v
```

### Gotchas

- `config.ini` is gitignored (`*.ini` in `.gitignore`). You must create it locally or set `TELEGRAM_BOT_TOKEN` in the environment.
- The bot uses long-polling (`run_polling()`), which blocks the process. It requires outbound internet access to `api.telegram.org`.
- `python-telegram-bot` v13.x (the original version) is incompatible with Python 3.12+. The code has been migrated to v22+ async API.
