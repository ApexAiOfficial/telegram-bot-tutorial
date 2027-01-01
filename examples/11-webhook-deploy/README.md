# 11 – Webhook Deployment

This example runs the bot with an **authenticated webhook** instead of long polling. The public webhook path requires `BOT_TOKEN`, `WEBHOOK_URL`, `WEBHOOK_SECRET`, and `PORT` (or the default local port). If `WEBHOOK_SECRET` is missing, startup fails closed.

The canonical `requirements.txt` installs `python-telegram-bot[webhooks]==22.8`, which includes PTB's webhook runtime dependency.

## Local webhook test with ngrok

[ngrok](https://ngrok.com/) is a separate program that gives your computer a public `https://` address for a while. It is not part of `requirements.txt`. You need it once:

- Install it from [ngrok.com/download](https://ngrok.com/download) and check it with `ngrok version`.
- Create an ngrok account and connect the program to it, as [ngrok's start guide](https://ngrok.com/docs/start) shows. Without this step the tunnel does not open.

If you don't want another account, skip this part and use one of the [deployment guides](../../deployment/) instead; there the platform gives you the address.

1. Start a tunnel to port 8443 in its own terminal and leave it running: `ngrok http 8443`. It shows a public `https://` address.
2. Make a random secret:
   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(32))"
   ```
3. Open the `.env` file in the repository folder in an editor and fill in the values there. Don't type the token or the secret into a terminal command, because the shell keeps a history.
   ```
   BOT_TOKEN=the token from BotFather
   WEBHOOK_URL=https://the-address-ngrok-shows/webhook
   WEBHOOK_SECRET=the random secret from step 2
   PORT=8443
   ```
4. Start the bot from the repository folder:
   ```bash
   python examples/11-webhook-deploy/bot.py
   ```

When you go back to a polling example, stop this bot first. The polling examples remove the webhook when they start.

PTB's `run_webhook()` receives the full public `webhook_url` and `secret_token`, so it can register the webhook itself. You do not need a second manual `setWebhook` call when using this path.

## Deploying to a PaaS

Set the same four values in the platform's secret/environment-variable UI. The service must listen on the platform-provided `PORT` and on `0.0.0.0` where the platform requires it. See the provider-specific deployment guides.

## Common mistakes

- Omitting the webhook path from `WEBHOOK_URL`.
- Leaving `WEBHOOK_SECRET` blank; this example intentionally refuses to start.
- Binding to localhost or a hard-coded port when the platform injects `PORT`.
- Leaving this bot running while you start a polling example with the same token.
