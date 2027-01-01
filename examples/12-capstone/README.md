# 12 – Capstone

This capstone example combines several features learned throughout the tutorial: commands, inline keyboards, callback queries, conversation state, persistence, and logging with an error handler.  The bot presents a menu that allows the user to view or update their favourite colour.  Favourite colours are stored using `PicklePersistence` so they persist across bot restarts.

## Files

* `bot.py` – main script implementing the capstone bot.
* `capstone_data.pkl` – generated at runtime to store user data persistently; ignored by version control.

## Running the example

1. Ensure your `.env` file includes `BOT_TOKEN`.
2. Install dependencies if necessary.
3. Run the bot:
   ```bash
   python bot.py
   ```
   The first lines include a `PTBUserWarning` about `per_message`.  It is a general reminder from `python-telegram-bot` and no error here: this bot keeps one conversation per user in a chat, which is what it needs.
4. Send `/start` to display the main menu.
5. Select **Show favourite colour** to view your currently stored colour (if any).
6. Select **Update favourite colour** and send a new colour.  The bot saves the value and returns to the menu.
7. Restart the bot and verify that your colour is remembered.

## What changed since previous examples

* Combined inline keyboards and conversation handlers into a cohesive user flow.
* Added persistent storage using `PicklePersistence`.
* Added the logging setup and the error handler from example 09, so an error is logged, with the bot token replaced, and the user gets an answer.
* Pressing **Show favourite colour** twice is not an error: Telegram refuses an edit that changes nothing, and the bot ignores exactly that answer.
* Allowed re-entering the conversation handler when pressing **Update favourite colour** again.

## Common mistakes

- Forgetting to specify `allow_reentry=True` in the conversation handler.  Without it, callback queries may not trigger the conversation again.
- Registering a generic callback query handler before the conversation handler.  The `UPDATE` callback must enter the conversation first, while `SHOW` is handled by a separate pattern-specific callback handler.

## Where to go next

You have reached the last example.  From here you can:

* Pick your next feature in the [capability map](../../docs/11-capability-map.md).
* Put your bot online with [chapter 10](../../docs/10-hosting-and-deployment.md) and the [deployment guides](../../deployment/).
* Go through the [smoke test checklist](../../qa/smoke-test-checklist.md) to check that every example works for you.
