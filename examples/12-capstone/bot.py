"""
Example 12 – Capstone bot

This example combines concepts from previous stages: commands, inline
keyboards, callback queries, conversation state, and persistence.  The bot
presents a menu with options to view and update the user’s favourite colour.
Favourite colours are stored persistently using `PicklePersistence`.
Logging and the error handler work as in example 09.
"""

import logging
import os
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.error import BadRequest, InvalidToken
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ConversationHandler,
    MessageHandler,
    ContextTypes,
    PicklePersistence,
    filters,
)

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing. Copy .env.example to .env and set BOT_TOKEN.")


class HideTokenFormatter(logging.Formatter):
    """Replace the bot token in every log line, error details included."""

    def format(self, record: logging.LogRecord) -> str:
        return super().format(record).replace(TOKEN, "[BOT_TOKEN]")


log_handler = logging.StreamHandler()
log_handler.setFormatter(
    HideTokenFormatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
)
logging.basicConfig(level=logging.INFO, handlers=[log_handler])
# httpx logs every request URL at INFO, and Bot API URLs contain the bot token.
# Keep it at WARNING: the log stays short, and the URLs stay out of it.
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

ASK_FAVORITE = 0
# New text messages only: not commands, and not edits of an earlier message.
ANSWER = filters.UpdateType.MESSAGE & filters.TEXT & ~filters.COMMAND
# Longer answers are not saved: a message may hold 4,096 characters, and the bot repeats this text in its own.
MAX_LENGTH = 64


def main_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("Show favourite colour", callback_data="SHOW")],
        [InlineKeyboardButton("Update favourite colour", callback_data="UPDATE")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "Welcome to the capstone bot!", reply_markup=main_menu()
    )


async def show_favorite(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    favorite = context.user_data.get("favorite_color")
    if favorite:
        text = f"Your favourite colour is {favorite}."
    else:
        text = "You haven't set a favourite colour yet."
    try:
        await query.edit_message_text(text, reply_markup=main_menu())
    except BadRequest as error:
        # Pressing the button twice gives the same text again. Telegram refuses an
        # edit that changes nothing; the message is already right, so go on.
        if "not modified" not in str(error):
            raise


async def ask_favorite(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        "What is your favourite colour? Send it as a normal message. Use /cancel to stop."
    )
    return ASK_FAVORITE


async def set_favorite(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    if len(update.message.text) > MAX_LENGTH:
        await update.message.reply_text("That is too long for a colour. Please send a shorter one.")
        return ASK_FAVORITE
    context.user_data["favorite_color"] = update.message.text
    await update.message.reply_text(
        f"Favourite colour saved as {update.message.text}.", reply_markup=main_menu()
    )
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    await update.effective_message.reply_text("Cancelled.", reply_markup=main_menu())
    return ConversationHandler.END


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Log the error and send a generic message to the user."""
    logger.error("Exception while handling an update", exc_info=context.error)
    if isinstance(update, Update) and update.effective_message:
        await update.effective_message.reply_text(
            "An unexpected error occurred. Please try again later."
        )


def main() -> None:
    persistence = PicklePersistence(filepath="capstone_data.pkl")
    application = Application.builder().token(TOKEN).persistence(persistence).build()

    # Register the conversation handler before the generic callback handler so
    # UPDATE callbacks enter the conversation instead of being consumed elsewhere.
    conv_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(ask_favorite, pattern="^UPDATE$")],
        states={
            ASK_FAVORITE: [MessageHandler(ANSWER, set_favorite)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
        allow_reentry=True,
    )

    application.add_handler(CommandHandler("start", start))
    application.add_handler(conv_handler)
    application.add_handler(CallbackQueryHandler(show_favorite, pattern="^SHOW$"))
    application.add_error_handler(error_handler)
    try:
        application.run_polling()
    except InvalidToken:
        # The library puts the token into this error's text. End with our own text instead.
        raise SystemExit(
            "Telegram rejected BOT_TOKEN. Check it in .env, or get a new one from @BotFather."
        ) from None


if __name__ == "__main__":
    main()
