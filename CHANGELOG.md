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