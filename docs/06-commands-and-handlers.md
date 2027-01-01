# 06 – Commands and Handlers

## What you will build

You will extend your bot to support multiple **commands** beyond `/start`.  Commands let users invoke specific actions by sending messages beginning with a slash (`/`).  You will also learn about **message handlers** and **filters** so your bot only reacts to certain types of updates.  At the end of this chapter you will have a bot that responds to `/start`, `/help`, and `/caps`, and still echoes other text messages.

## Why this concept exists

Handlers are the core abstraction in **python-telegram-bot**.  A handler tells the application “when you see an update matching this filter, call this function”.  Commands provide a simple user interface for features and are automatically recognized by Telegram clients.  Filters keep your handlers focused and prevent unintended triggers.

## Prerequisites

* Complete Stage 5 (Polling vs Webhooks) and understand how updates reach your bot.
* Your `.env` contains a valid `BOT_TOKEN`.

## Code/files involved

* `examples/02-commands/bot.py` – new script implementing additional commands.
* `.env` – still holds your bot token.

## Implement commands and handlers

1. **Stop the last bot** with Ctrl+C (two copies with the same token block each other), then go to this example’s folder.  The folder and a finished `bot.py` are already in the repository, so you can also just read and run that file:
   ```bash
   cd ../..
   cd examples/02-commands
   ```
   `cd ../..` takes you from the previous example back to the repository folder.  Skip it if you are there already.
2. **Write `bot.py`** with the following content:
   ```python
   import os
   from dotenv import load_dotenv
   from telegram import Update
   from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

   load_dotenv()
   TOKEN = os.getenv("BOT_TOKEN")
   if not TOKEN:
       raise RuntimeError("BOT_TOKEN is missing. Copy .env.example to .env and set BOT_TOKEN.")

   # Telegram accepts at most 4,096 characters in one message.
   MAX_LENGTH = 4096

   async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
       await update.effective_message.reply_text("Welcome! Use /help to see available commands.")

   async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
       text = (
           "Available commands:\n"
           "/start – greet the user\n"
           "/help – show this help message\n"
           "/caps <text> – convert text to uppercase"
       )
       await update.effective_message.reply_text(text)

   async def caps(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
       # Join all arguments passed to the command and convert to uppercase
       if context.args:
           text_caps = ' '.join(context.args).upper()
           # Uppercase text can be longer than the original: "ß" becomes "SS".
           if len(text_caps) > MAX_LENGTH:
               await update.effective_message.reply_text("That is too long. Please send a shorter text.")
               return
           await update.effective_message.reply_text(text_caps)
       else:
           await update.effective_message.reply_text("Usage: /caps <text>")

   async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
       # Echo any non-command text
       if update.message and update.message.text:
           await update.message.reply_text(update.message.text)

   def main() -> None:
       application = Application.builder().token(TOKEN).build()
       application.add_handler(CommandHandler("start", start))
       application.add_handler(CommandHandler("help", help_command))
       application.add_handler(CommandHandler("caps", caps))
       application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
       application.run_polling()

   if __name__ == "__main__":
       main()
   ```
3. **Run the bot**:
   ```bash
   python bot.py
   ```
4. **Talk to your bot**: Send `/help` and `/caps hello world` to see the responses.  Non-command messages will still be echoed.

## Verify it

* The bot responds correctly to `/start`, `/help`, and `/caps`.
* The `caps` command returns uppercase text for any arguments provided.
* Messages not starting with `/` are echoed.

## What just happened

You created new **command handlers** to respond to specific slash commands.  You also used a **message handler** with a filter to match only text that is not a command.  The `context.args` list contains arguments passed to the command.  This pattern scales to many commands while keeping your handlers clear.

**Edited messages.** When someone edits a message, Telegram sends a new update.  Its text is then in `update.edited_message`, and `update.message` is empty.  PTB runs command handlers for edited commands too, so the command functions here use `update.effective_message`, which is whichever of the two is there.  The echo function checks `update.message` first and so ignores edits.

## Common mistakes

- **Not using filters**: Without `~filters.COMMAND`, the echo handler will reply to commands as well, producing confusing duplicate messages.
- **Forgetting to join arguments**: `context.args` is a list; use `' '.join(context.args)` to reconstruct the full text.
- **Registering handlers in the wrong order**: Command handlers should come before more generic handlers.  The application checks handlers in the order they were added.

## Troubleshooting links

If commands do not trigger:

- In a group, a bot with **privacy mode** on (the default) still receives commands addressed to it, such as `/help@YourBotName`; it does not need to be an administrator for that.
- Privacy mode is a setting of the bot, not of anyone's Telegram app.  To let the bot see every group message, turn privacy mode off with BotFather's `/setprivacy`, or make the bot an administrator.  If the bot is already in the group when you turn privacy mode off, remove it and add it again; [the change only works after that](https://core.telegram.org/bots/features#privacy-mode).

## Where it fits in the lifecycle

This chapter focuses on the **handler** layer.  Commands are a special type of message that the application recognises and routes to your defined function.

## Next step

Continue to [07 – Keyboards and Callbacks](07-keyboards-and-callbacks.md) to learn how to add inline keyboards and handle user interactions beyond plain text.
