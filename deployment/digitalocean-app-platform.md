# Deployment on DigitalOcean App Platform (comparison)

DigitalOcean App Platform is an optional managed-PaaS path for the tutorial's webhook example.

## 1. Create the app

1. In DigitalOcean, create an **App** from the GitHub repository.
2. Configure a Python **web service** with build command `pip install -r requirements.txt`.
3. Set the run command to `python examples/11-webhook-deploy/bot.py`.
4. Choose a paid web-service size appropriate to the bot. DigitalOcean's current free App Platform tier is for static-site-only apps; a Python webhook service uses dynamic compute.

## 2. Environment variables

Set these before the first deployment, because the bot stops at once without them. App Platform assigns the starter domain on `ondigitalocean.app` only after a successful deployment, so use its variable `${APP_URL}` for the address:

| Key | Value | Notes |
|---|---|---|
| `BOT_TOKEN` | BotFather token | Required |
| `WEBHOOK_URL` | `${APP_URL}/webhook` | Required; App Platform replaces `${APP_URL}` with the app's own `https://` address ([environment variables](https://docs.digitalocean.com/products/app-platform/how-to/use-environment-variables/)) |
| `WEBHOOK_SECRET` | 16-256 random letters/digits/`_`/`-` characters | **Required for this public webhook path** |
| `ADMIN_IDS` | Comma-separated admin IDs | Optional |
| `PORT` | Provided by App Platform (do **not** set) | It holds the service's **HTTP Port**, 8080 unless you change it; the example reads it |

### If the first deployment fails

DigitalOcean's documentation does not say whether `${APP_URL}` already has a value before the first successful deployment. If it doesn't, the log shows `WEBHOOK_URL must be a public HTTPS URL`. Then get the address first, with a small web page in place of the bot:

1. In the app's settings, open the web service and change its run command to `python -m http.server 8080 --directory docs`. It shows only this repository's `docs` folder. If you changed the **HTTP Port**, use that number instead of 8080.
2. Deploy. After a successful deployment, App Platform shows the app's address, which ends in `.ondigitalocean.app`.
3. Set `WEBHOOK_URL` to that address with `/webhook` at the end, for example `https://your-app.ondigitalocean.app/webhook`.
4. Change the run command back to `python examples/11-webhook-deploy/bot.py` and deploy again.

Don't put in an address that isn't yours to get the bot started: the bot would register it with Telegram, and your users' messages would go there.

DigitalOcean documents `*.ondigitalocean.app` as the App Platform starter-domain family. `digitaloceanspaces.com` is not an App Platform ingress domain. See [App Platform domain documentation](https://docs.digitalocean.com/products/app-platform/how-to/manage-domains/).

## 3. Webhook registration

PTB's `run_webhook()` receives `WEBHOOK_URL` and `WEBHOOK_SECRET` and registers the webhook during startup. Verify with Telegram `getWebhookInfo` after deployment; the [VPS guide](vps-generic.md#step-6--check-the-webhook) shows a way that keeps the token out of your shell history. The address should be your app's own, ending in `/webhook`. If it isn't, put the address App Platform shows into `WEBHOOK_URL` and deploy again.

## Pricing note (checked 2027-01-01)

DigitalOcean currently provides a free App Platform tier for apps composed only of static-site components. Web services/workers/jobs use paid compute. Recheck [App Platform pricing](https://docs.digitalocean.com/products/app-platform/details/pricing/) before deployment.

## Troubleshooting

- **App does not start:** inspect build/runtime logs and confirm `requirements.txt` installs successfully.
- **Webhook does not trigger:** verify the actual `ondigitalocean.app` or custom domain, HTTPS, `/webhook`, and secret.
- **Port mismatch:** remove any `PORT` variable you set yourself. App Platform sets it from the service's **HTTP Port** ([troubleshooting](https://docs.digitalocean.com/products/app-platform/how-to/troubleshoot-app/)).
