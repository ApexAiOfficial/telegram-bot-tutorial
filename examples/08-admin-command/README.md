# 08 – Admin Command

In some bots you need to restrict certain commands to trusted users (administrators).  This example demonstrates how to load a list of admin user IDs from the `ADMIN_IDS` environment variable and check the caller before executing an admin command.

## Files

* `bot.py` – implements `/start`, `/myid` and `/admin`.  The `/admin` command is restricted.

## Running the example

1. Ensure your `.env` file contains `BOT_TOKEN`.  Leave `ADMIN_IDS=` empty for now: nobody is an admin yet.
2. Install dependencies if needed.
3. Run the bot:
   ```bash
   python bot.py
   ```
4. Send `/myid` to the bot in a private chat.  It answers with your numeric Telegram user ID.  Then send `/admin`: the bot refuses, because your ID is not on the list yet.
5. Stop the bot with Ctrl+C, put the number into `.env` and save the file:
   ```
   ADMIN_IDS=123456789
   ```
   Use your own number.  For several admins, separate the numbers with commas.
6. Start the bot again and send `/admin`.  Now you get the admin response.  From any other account, the bot still denies access.

A user ID is not a password: knowing it gives nobody access.  Telegram itself tells the bot who sent a message, and that is what the bot compares with the list.

## What changed since the previous examples

* Introduced environment variable `ADMIN_IDS` containing a comma-separated list of authorised user IDs.
* Added a handler that checks `update.effective_user.id` against this set before proceeding.

## Common mistakes

- Putting an `@username` into `ADMIN_IDS`.  It has to be the number from `/myid`; with anything else the bot stops at startup and says so.
- Not converting IDs to integers when loading from environment variables; user IDs are integers, not strings.
- Forgetting to include your own user ID in `ADMIN_IDS` when testing the command, or to restart the bot after changing `.env`.
