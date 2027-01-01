# 10 – Docker Intro

This example shows how to run your bot inside a Docker container.  Containerising your bot makes deployments reproducible and portable across platforms that support Docker.

**This stage is optional.**  No later example needs Docker.  To skip it, go on with [11 – Webhook Deployment](../11-webhook-deploy/README.md) or [12 – Capstone](../12-capstone/README.md).

## Files

| File | Purpose |
|---|---|
| `bot.py` | The bot code (echo bot with `/start`). |
| `Dockerfile` | Instructions to build a Docker image. |

## Before you start: install Docker

Docker is a separate program.  `requirements.txt` does not install it.

1. Install it for your system:
   * Windows: [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/).  The page lists what your PC needs, such as WSL 2 and virtualization.
   * macOS: [Docker Desktop for Mac](https://docs.docker.com/desktop/setup/install/mac-install/).
   * Linux: [Docker Engine](https://docs.docker.com/engine/install/).  To run `docker` without `sudo`, follow the [steps after the installation](https://docs.docker.com/engine/install/linux-postinstall/).
2. On Windows and macOS, open Docker Desktop and wait until it says that the engine is running.
3. Check it:
   ```bash
   docker version
   ```
   You should see a `Client` part and a `Server` part.  If there is an error instead of the `Server` part, the engine is not running yet, or your user may not use it.

## Building and running with Docker

Stop the last bot with Ctrl+C first: two copies with the same token block each other.

1. Build the Docker image **from the repository root** so the Dockerfile can copy `requirements.txt` and `.env.example`:
   ```bash
   docker build -f examples/10-docker/Dockerfile -t telegram-bot-example:latest .
   ```
2. Use the `.env` file you already have in the repository folder; it holds your `BOT_TOKEN`.  Don't copy `.env.example` over it, because that would delete your token and your admin ID.  Write the values without quotes: `docker run --env-file` passes quotes on as part of the value.
   The `.dockerignore` file in the repository root keeps `.env` out of what Docker reads for the build.
3. Run the container from the repository root, passing the environment file:
   ```bash
   docker run --env-file .env telegram-bot-example:latest
   ```
4. Send `/start` or any text to your bot to test it.

## What changed since previous examples

* Added a Dockerfile using `python:3.13-slim` as the base image.
* Installed dependencies via `pip install -r requirements.txt` within the container.
* Ran the bot as the normal user `bot` inside the container instead of root.  The folder `/app` itself belongs to root, so a bot that saves files, such as examples 07 and 12, needs a folder that `bot` may write to.
* Provided instructions to build and run the image with environment variables.

## Common mistakes

- Building from the wrong directory.  Use the documented repo-root build command with `-f examples/10-docker/Dockerfile`.
- Docker is installed but not running.  `docker version` then shows no `Server` part.
- Not passing the `.env` file when running the container; the bot will raise an error due to missing `BOT_TOKEN`.
