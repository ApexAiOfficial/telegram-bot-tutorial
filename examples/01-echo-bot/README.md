# 01 – Echo Bot

This example demonstrates the simplest possible Telegram bot.  It listens for the `/start` command and echoes any text messages back to the user.  Use this project to verify that your environment and token are configured correctly.

## Files

* `bot.py` – the bot source code.  It reads `BOT_TOKEN` from the `.env` file in the repository folder.

## Running the example

1. Install dependencies (once per environment):
   ```bash
   pip install python-telegram-bot==22.8 python-dotenv
   ```
2. Check that the `.env` file in the repository folder contains your `BOT_TOKEN`.  You made it in [stage 01](../../docs/01-absolute-zero-setup.md), and all examples share it.  Don't put a second `.env` into this folder: the bot would read that one instead.  An older version of this page told you to make one here.  If you still have it, move your token to the `.env` in the repository folder first, then delete the one in this folder.
3. Run the bot:
   ```bash
   python bot.py
   ```
4. In Telegram, open your bot (created via BotFather), send `/start`, then send any text message.  The bot should reply with the same text.

## What changed since the previous stage

This is the first runnable example.  It introduces `CommandHandler` for `/start` and `MessageHandler` with a simple filter for text.  It also demonstrates loading environment variables from `.env` using `dotenv`.

## Common mistakes

- Not creating a `.env` file with your bot token.
- Forgetting to activate your virtual environment before running the bot.
- Leaving the echo handler too broad (e.g. not excluding commands).  This example excludes them with `~filters.COMMAND`.
