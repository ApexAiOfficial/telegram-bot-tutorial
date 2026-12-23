# Deployment on a Generic VPS (advanced)

This guide explains how to deploy your bot on a **Virtual Private Server (VPS)**, such as those offered by Hetzner Cloud, DigitalOcean Droplets, or other providers.  A VPS gives you full control over the operating system, packages, and networking.  However, it requires more administrative effort.  Use this guide if you are comfortable managing Linux servers and want maximum flexibility.

## Prerequisites

* A VPS running a recent version of Ubuntu or Debian.  Allocate at least 512 MB of RAM and a small CPU core.
* A domain name that already points to your server’s IP address.  Telegram only sends webhooks to HTTPS.
* SSH access to the server with sudo privileges.
* A bot token and other environment variables.

## Step 1 – Update and install dependencies

SSH into your server and run:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y git python3 python3-venv python3-pip nginx certbot python3-certbot-nginx
```

These commands update the package lists, install security updates, and install Git, Python, Nginx and Certbot.

## Step 2 – Clone the repository

As a normal user (not root), in your home folder:

```bash
git clone https://github.com/ApexAiOfficial/telegram-bot-tutorial.git
cd telegram-bot-tutorial
```

Create your settings file and open it in an editor:

```bash
cp .env.example .env
chmod 600 .env
nano .env
```

Set `BOT_TOKEN`, `WEBHOOK_URL=https://yourdomain.com/webhook`, `PORT=8443` and a random `WEBHOOK_SECRET`.  Step 3 shows how to make the secret.

## Step 3 – Create a virtual environment and install packages

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

PTB 22.8 needs Python 3.10 or newer; check with `python3 --version`.

Make a random secret and put it in `.env` as `WEBHOOK_SECRET`:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

## Step 4 – Configure Nginx and TLS

Nginx receives the HTTPS requests and passes them to your bot, which listens on port 8443 on the same server.

1. Create `/etc/nginx/sites-available/telegram-bot` (for example with `sudo nano`), and put your own domain in it:
   ```nginx
   server {
       listen 80;
       server_name yourdomain.com;

       location /webhook {
           proxy_pass http://127.0.0.1:8443;
           proxy_set_header Host $host;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;
       }

       location / {
           return 200 'OK';
       }
   }
   ```
2. Enable the site, test the configuration and reload Nginx:
   ```bash
   sudo ln -sf /etc/nginx/sites-available/telegram-bot /etc/nginx/sites-enabled/telegram-bot
   sudo nginx -t
   sudo systemctl reload nginx
   ```
3. Get a certificate.  Certbot adds the HTTPS part to the file from step 1 and renews the certificate by itself:
   ```bash
   sudo certbot --nginx -d yourdomain.com
   ```

Open ports 80 and 443 in your firewall.  Keep port 8443 closed to the outside: only Nginx needs it.

## Step 5 – Run the bot as a service

A service starts the bot again after a crash or a reboot.  Create `/etc/systemd/system/telegram-bot.service` and replace `youruser` with your user name in all three places:

```ini
[Unit]
Description=Telegram bot
After=network-online.target
Wants=network-online.target

[Service]
User=youruser
WorkingDirectory=/home/youruser/telegram-bot-tutorial
ExecStart=/home/youruser/telegram-bot-tutorial/venv/bin/python examples/11-webhook-deploy/bot.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

The bot reads its settings from the `.env` file.  Start it, now and at every boot, and look at its log:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now telegram-bot
sudo journalctl -u telegram-bot -n 30
```

After you change `.env` or the code, run `sudo systemctl restart telegram-bot`.

## Step 6 – Check the webhook

The bot registers its own webhook when it starts: `run_webhook()` sends `WEBHOOK_URL` and `WEBHOOK_SECRET` to Telegram, so there is no need to call `setWebhook` by hand.  To check it without typing the token anywhere, run this in the repository folder with the virtual environment active:

```bash
python - <<'EOF'
import asyncio, os
from dotenv import load_dotenv
from telegram import Bot

load_dotenv(".env")

async def check():
    async with Bot(os.environ["BOT_TOKEN"]) as bot:
        info = await bot.get_webhook_info()
        print("url:", info.url)
        print("waiting updates:", info.pending_update_count)
        print("last error:", info.last_error_message)

asyncio.run(check())
EOF
```

The address should be `https://yourdomain.com/webhook` and the last error should be `None`.  Then send your bot a message: it should answer.

## Maintenance and monitoring

* Keep your system packages and Python dependencies up to date.
* Watch the log for errors: `sudo journalctl -u telegram-bot -f`.
* Check that the certificate renews: `sudo certbot renew --dry-run`.

## Notes

Deploying to a VPS offers full control but also full responsibility.  You must handle security updates, firewall rules, backups, and scalability yourself.  This path is considered **advanced** and is provided for completeness.
