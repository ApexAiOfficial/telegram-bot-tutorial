# Deployment on Render (canonical)

This guide shows how to deploy your bot using the **Render** platform.  Render is the canonical hosting solution for this tutorial because it offers persistent services, managed TLS, custom domains, health checks, and simple configuration.  **Use a paid plan** for production bots; the free tier is suitable only for demonstrations because a free service spins down after 15 minutes without traffic and takes about a minute to wake up again.

## Prerequisites

* A Render account.  Sign up at [render.com](https://render.com/) if you don’t have one.
* A GitHub repository with your bot’s source code (do **not** commit `.env`).  The instructions below assume the repository has been published and connected to Render.
* A bot token from BotFather and, optionally, a list of admin user IDs. The public webhook path also requires a webhook secret.

## Step 1 – Create a new Web Service

1. Log in to the Render dashboard.
2. Click **New** → **Web Service**.
3. Connect your GitHub account and select the repository containing your bot.
4. Choose a **Name** for the service (e.g. `telegram-bot-tutorial`).  Render will generate a default domain like `telegram-bot-tutorial.onrender.com`; it may differ a little if the name is taken, so look at the address shown on the service’s page.
5. Select **Language** as “Python”.
6. In **Build Command**, enter:
   ```bash
   pip install -r requirements.txt
   ```
7. In **Start Command**, specify how to run your webhook server.  For example, if your bot uses `examples/11-webhook-deploy/bot.py` with PTB’s built-in webhook server, enter:
   ```bash
   python examples/11-webhook-deploy/bot.py
   ```
   Adjust the path if your main script is elsewhere.
8. Choose a **paid** plan; the smallest one (0.5 CPU, 512 MB, formerly called Starter) is enough.  The free plan is for demos only and will spin down.  See [Render’s plan names](https://render.com/docs/compute-plans-update).

Don’t deploy yet: the bot stops at once if its settings are missing.

## Step 2 – Configure environment variables

On the same page, set the following environment variables (they are under **Advanced**).  Later you find them on the service’s **Environment** page:

| Variable | Value | Notes |
|---|---|---|
| `BOT_TOKEN` | Your bot token from BotFather | Mandatory |
| `ADMIN_IDS` | Comma-separated list of Telegram user IDs | Optional |
| `WEBHOOK_URL` | `https://<your-service-name>.onrender.com/webhook` | Must match your service’s domain and route |
| `PYTHON_VERSION` | A full version number, such as `3.13.4` | Optional. New Render services use Python 3.14, which PTB 22.8 supports; set this only if you want the tutorial’s 3.13 ([Render: Python version](https://render.com/docs/python-version)) |
| `PORT` | Automatically provided by Render (do **not** set) | The webhook example reads `PORT` and passes it to `run_webhook` |
| `WEBHOOK_SECRET` | A 16-256 character random value using letters, digits, `_`, or `-` (required for this public webhook path) | Required so Telegram webhook requests are authenticated with the secret-token header |

Render automatically injects `PORT` into the environment.  Your code must read it and listen on that port; the webhook example already does (`port=int(os.getenv("PORT", "8443"))`).

## Step 3 – Let the bot register its webhook

You don’t need to call `setWebhook` yourself.  When `examples/11-webhook-deploy/bot.py` starts, PTB’s `run_webhook()` registers `WEBHOOK_URL` and `WEBHOOK_SECRET` with Telegram for you; the example passes `listen`, `port`, `url_path`, `webhook_url` and `secret_token`.  See [`Application.run_webhook`](https://docs.python-telegram-bot.org/en/v22.8/telegram.ext.application.html#telegram.ext.Application.run_webhook) for the details.

Skip the manual `curl https://api.telegram.org/bot<token>/setWebhook` route you may see elsewhere: a token typed into a command ends up in your shell history.

## Step 4 – Health checks

Render’s default health check is a TCP probe: it checks that something is listening on your service’s port.  Keep that default for this example.  PTB’s webhook server only answers Telegram’s POST requests on the webhook path, so it has no route that returns `200 OK` to an HTTP health check; leave the **Health Check Path** empty.

If you later put the bot behind your own web framework with a tested `GET /health` route that returns `200 OK`, you can switch Render to an HTTP health check on that path.

## Step 5 – Deploy and verify

1. Click **Deploy web service**.  Render will build the image and start your bot.
2. Monitor the **Logs** tab for startup output and error messages.  Look for `Application started`: the bot writes that line only after Telegram has accepted the webhook.  If the service got another address than you put into `WEBHOOK_URL`, correct the variable and deploy again.
3. Send a message to your bot on Telegram.  It should respond as defined in your code.

## Limitations of the free tier

A free web service spins down after 15 minutes without inbound traffic.  The next request, such as Telegram delivering an update to your webhook, wakes it up again, which takes about a minute, so the first reply after a quiet spell is slow.  Telegram repeats a webhook request that fails, but it gives up after a number of attempts, so don’t rely on the free tier for a bot people use.

Files are a separate problem, and not only on the free tier: every Render service has an ephemeral filesystem, so anything written to local disk (such as the pickle files from examples 07 and 12) is lost when the service redeploys, restarts or spins down.  Paid services can keep files on an attached persistent disk; free services can’t.  Use the free tier for testing and demos, and a paid instance for a bot people rely on.

## Troubleshooting

* **Bot doesn’t respond**: Check the webhook status using `getWebhookInfo`.  Ensure the URL is correct and uses `https://`.
* **502/504 errors**: Your bot may be listening on the wrong port.  Make sure your code listens on the `PORT` Render injects.  PTB’s `run_webhook` defaults to port 80, so pass the port in, as the example does.
* **Webhook fails with timeout**: The bot must answer Telegram quickly.  Long tasks should be offloaded to background jobs.
* **Secret token mismatch**: If you set a `WEBHOOK_SECRET`, make sure that `WEBHOOK_SECRET` is the value the running bot started with.  PTB checks the `X-Telegram-Bot-Api-Secret-Token` header itself and answers 403 when it doesn’t match; a restart registers the current secret with Telegram again.

For additional assistance, consult Render’s [official documentation](https://render.com/docs) and PTB’s [`Application.run_webhook` reference](https://docs.python-telegram-bot.org/en/v22.8/telegram.ext.application.html#telegram.ext.Application.run_webhook).
