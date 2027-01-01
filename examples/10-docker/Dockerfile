# Use official Python runtime. 3.13-slim keeps the image small.
FROM python:3.13-slim

WORKDIR /app

# Build context is the repository root.
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Run the bot as a normal user, not as root. This bot writes no files.
RUN useradd --create-home bot

COPY --chown=bot:bot examples/10-docker/bot.py /app/bot.py
COPY --chown=bot:bot .env.example /app/.env.example

USER bot

CMD ["python", "bot.py"]
