# Changelog

All notable changes to this project will be documented in this file.  Dates are in UTC.

## [0.2.0] - 2027-01-01

### Fixed

- Example 12: no logging and no error handler, so after an error the user got no answer. It now has the setup of example 09, which also hides the token in the logs. Pressing **Show favourite colour** twice no longer counts as an error.
- Example 10: the container runs the bot as a normal user instead of root.
- Chapters 3, 6, 7 and 8: the programs in the text are again the same as the files in `examples/`; the check for a missing token was left out. The code in chapter 9 shows its imports.
- Chapter 4 and example 09: an exception in a handler does not stop the bot. python-telegram-bot logs it and goes on; only the user gets no answer.
- Chapters 4 and 5, example 11 and troubleshooting: `run_polling()` deletes a webhook by itself when it starts. The usual reason for a conflict is a second running copy.
- Chapters 4, 6 and 7, the glossary and two diagrams: `Dispatcher` no longer exists in python-telegram-bot; the `Application` does its work.
- Chapter 9 and the Render guide: python-telegram-bot checks the webhook secret itself and refuses wrong requests.
- Troubleshooting and chapter 2: bot tokens don't expire, `.env.example` is copied and not renamed, and the webhook example has no page for an HTTP health check.
- DigitalOcean: the bot needs `WEBHOOK_URL` to start, but the domain exists only after a successful deployment; the guide now uses `${APP_URL}` and has a second way if that address is not there yet. `PORT` comes from the platform.
- Render: the settings are entered before the first deployment, the fields have their current names, and the guide names the log line to look for (`Application started`). Railway: what a first deployment without settings looks like.
- Diagrams: the deployment decision tree did not render, and the update lifecycle file differed from chapter 0.
- Example 10: says that Docker is a separate program, how to install and check it, and that the stage can be skipped.
- Examples 01, 02 and 10 and the QA checklist no longer tell you to copy `.env.example` again. In stage 10 that deleted your token and admin ID, and a copy inside an example folder was read instead of your real `.env`; both pages and the troubleshooting guide say what to do with an old copy.
- Quickstart and QA checklist: what to do when `python3` is not 3.13.
- Windows: the version check and the virtual environment use `py -3.13`, and the webhook row in the QA checklist works in every shell.
- Example 06 asks again for a very long name or an answer that is not one of the age buttons, and `/caps` in example 02 refuses a text that gets too long in capitals. Before, Telegram rejected the bot's reply and the user got no answer.
- Example 12 ends with links to what you can do next.
- Example 08: it asked for your own numeric user ID and never said how to find it. New command `/myid` shows it, and the steps start with an empty `ADMIN_IDS`.
- Example 11: the ngrok test now says that ngrok is a separate program that needs an account, with links, and names the way without it.
- Editing an old message into a command made the examples log an `AttributeError`, because `update.message` is empty for an edit. Command functions now use `update.effective_message`; the conversation examples (06, 07, 12) take only new messages as answers. Chapter 6 explains it.
- Examples 07 and 12: a colour longer than 64 characters is refused. Before, a very long one was saved and the bot could then no longer show it.
- Privacy mode: after turning it off, the bot has to be removed from a group and added again (chapter 6, troubleshooting).
- Troubleshooting: a bot's owner can invite up to 10 users at once since Bot API 10.5, so "bots can never write first" is no longer the whole truth.
- Chapter 7: both scripts stopped at once with `This event loop is already running`, because `run_polling()` was called inside `asyncio.run()`. They now use a plain `main()`, as the files in `examples/` already did.
- Chapters 6 to 8: every step says to stop the last bot and starts from the right folder. Before, `mkdir -p` and `cd` made a second set of folders inside the previous example.
- Chapter 4: updates are handled one at a time by default, and the first matching handler wins. The text said the opposite, and named `Application.run_async`, which does not exist.
- Chapter 3: the bot prints nothing while it runs; and what really happens without `~filters.COMMAND`.
- Example 11: the token and the webhook secret go into `.env`, not into shell commands, and the secret is generated instead of copied from the page.
- New `.dockerignore`, so that `.env` and saved user data are not sent to the Docker builder.
- VPS guide: Git is installed, Nginx is set up before the certificate is requested, a complete systemd service is included, and the webhook check no longer puts the token on a command line.
- Render: the new plan name, and Python 3.14 as Render's default for new services. Fly.io: its free plan is a small monthly credit, not a free server. Rate limits: wait as long as `retry_after` says.
- Examples 09 and 11 no longer write the bot token to the logs. With the root logger at `INFO`, `httpx` logged every Bot API request URL, and those URLs contain the token; both examples now set the `httpx` logger to `WARNING`, as the python-telegram-bot examples do.
- Examples 09, 11 and 12: when Telegram rejects the token, python-telegram-bot puts that token into its error text. These examples now replace the token in every log line and end with a plain message.
- The webhook header name `X-Telegram-Bot-Api-Secret-Token` (and words such as `python-dotenv`) used non-breaking hyphens (U+2011), so text copied from the docs did not match; every file now uses plain ASCII hyphens.
- Polling while a webhook is set gives a conflict error, not duplicate updates (chapter 4, troubleshooting).
- In groups, a bot in privacy mode still receives commands addressed to it; privacy mode is a bot setting (BotFather `/setprivacy`), not a client setting (chapter 6).
- BotFather does not grant chat rights; the chat's admins do (troubleshooting).
- Capability map: digital goods are paid only in Telegram Stars; bot menus can also be set through the Bot API; rich messages (Bot API 10.1) are structured text and streamed replies, with buttons since 10.3.
- Comparisons: the newest Bot API is 10.5 (2026-11-22, checked 2027-01-01).
- Stage 01 now clones the repository first. It used to make an empty folder and then install from a `requirements.txt` that was never downloaded.
- PTB has no `SQLitePersistence` (22.8 ships `BasePersistence`, `DictPersistence` and `PicklePersistence`); chapter 8 and the glossary now describe SQLite as a custom-storage exercise.
- One virtual-environment name everywhere: `venv`, which `.gitignore` ignores. The QA checklist, the glossary and the VPS guide used `.venv`, which it did not; `.venv/` is now ignored too.
- Render: health checks default to a TCP probe, and PTB's webhook server has no GET route, so the guide says to keep TCP. The guide no longer says PTB's `run_webhook` reads `PORT` (it defaults to port 80); the example reads `PORT` itself. The dead PTB `deployment.html` link now points to `Application.run_webhook`, and a duplicate health-check section is gone.
- Render free tier: a spun-down free service wakes up on the next request (about a minute), so the guide no longer says requests simply fail; and every Render service has an ephemeral filesystem unless a persistent disk is attached (paid only). Chapter 10 says the same.
- Render and VPS guides no longer tell you to call `setWebhook` with `curl`: that puts the token in shell history, and the example registers its own webhook. The VPS guide checks it with `getWebhookInfo` without typing the token.
- Chapter 9 now says to log the update type and IDs only, not message text.
- Chapter 2 no longer echoes the token into `.env` (shell history), and its check now prints `True` only when a real-looking token is in place, never the token itself. A bare `os.getenv` in a REPL never read `.env` anyway.
- Chapter 8 warns to load only pickle files your own bot wrote.
- The echo-bot README listed `bot.py` twice.

### Changed

- Every example is now linked from a chapter; 05 and 09 to 12 were not.
- The README and stage 01 show how to activate the virtual environment in Windows PowerShell.
- Revalidation snapshot refreshed on 2027-01-01: Bot API 10.5 (2026-11-22), aiogram 3.34.0 and grammY at Bot API 10.5, PTB 22.8 still the newest release (native Bot API 10.0, pin kept). The framework rows, the Render, Railway, DigitalOcean and Fly.io rows and the pricing notes were rechecked the same day.

## [0.1.0] - 2026-06-16

### Added

- Initial public release of the **Telegram Bot Tutorial** repository.
- Scaffolded repository structure with top-level docs, diagrams, examples, deployment guides and QA checklist.
- Added documentation chapters covering absolute-zero setup, BotFather and token safety, Bot API fundamentals, backend reality, polling vs. webhooks, commands and handlers, keyboards and callbacks, state and persistence, security baseline, hosting and deployment, capability map, glossary and troubleshooting.
- Added seven Mermaid diagrams illustrating the update lifecycle, polling versus webhooks, handler routing, conversation state, project structure, deployment decision tree and webhook diagnostics.
- Added twelve runnable example bots demonstrating each stage from an echo bot to a capstone project.
- Added deployment guides for Render (canonical), Railway, DigitalOcean App Platform and a generic VPS.
- Added security checklist and responsible-use statement.
- Added revalidation policy and snapshot files.
- Added smoke-test checklist for all examples.

---

Future versions will be listed here as the tutorial is maintained.