# Changelog

All notable changes to this project will be documented in this file.  Dates are in UTC.

## [Unreleased]

### Fixed

- Examples 09 and 11 no longer write the bot token to the logs. With the root logger at `INFO`, `httpx` logged every Bot API request URL, and those URLs contain the token; both examples now set the `httpx` logger to `WARNING`, as the python-telegram-bot examples do.
- The webhook header name `X-Telegram-Bot-Api-Secret-Token` (and words such as `python-dotenv`) used non-breaking hyphens (U+2011), so text copied from the docs did not match; every file now uses plain ASCII hyphens.
- Polling while a webhook is set gives a conflict error, not duplicate updates (chapter 4, troubleshooting).
- In groups, a bot in privacy mode still receives commands addressed to it; privacy mode is a bot setting (BotFather `/setprivacy`), not a client setting (chapter 6).
- BotFather does not grant chat rights; the chat's admins do (troubleshooting).
- Capability map: digital goods are paid only in Telegram Stars; bot menus can also be set through the Bot API; rich messages (Bot API 10.1) are structured text and streamed replies, with buttons since 10.3.
- Comparisons: the newest Bot API is 10.5 (2026-11-22, checked 2026-12-15).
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

- The README and stage 01 show how to activate the virtual environment in Windows PowerShell.
- Revalidation snapshot refreshed on 2026-12-17: Bot API 10.5 (2026-11-22), aiogram 3.34.0 and grammY at Bot API 10.5, PTB 22.8 still the newest release (native Bot API 10.0, pin kept). The comparison rows and the Railway and DigitalOcean pricing notes were rechecked the same day.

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