# Project 5 – SyMoNeuRaLDeploy

Project 5 makes SyMoNeuRaL **production‑ready**:

- systemd service
- Caddy HTTPS reverse proxy
- Firewall (ufw)
- DNS + router config
- Backups & updates

## System User & Folders

```bash
sudo adduser symon
sudo usermod -aG sudo symon

sudo mkdir -p /opt/symoneural
sudo chown -R symon:symon /opt/symoneural
```

Clone backend:

```bash
cd /opt/symoneural
git clone https://github.com/YOUR_USER/YOUR_REPO.git backend
```

## Python Environment

```bash
cd /opt/symoneural/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

`.env`:

```env
APP_ENV=production
SECRET_KEY=CHANGE_THIS
DEBUG=False
```

## systemd Service

`/etc/systemd/system/symoneural.service`:

```ini
[Unit]
Description=SyMoNeuRaL Backend
After=network.target

[Service]
User=symon
WorkingDirectory=/opt/symoneural/backend
Environment="PATH=/opt/symoneural/backend/venv/bin"
ExecStart=/opt/symoneural/backend/venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
```

Enable + start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable symoneural
sudo systemctl start symoneural
systemctl status symoneural
```

## Caddy HTTPS

Install Caddy:

```bash
sudo apt install -y debian-keyring debian-archive-keyring apt-transport-https
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' | sudo apt-key add -
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' | sudo tee /etc/apt/sources.list.d/caddy-stable.list

sudo apt update
sudo apt install -y caddy
```

`/etc/caddy/Caddyfile`:

```caddyfile
symoneural.com {
    encode gzip

    handle_path /api/* {
        reverse_proxy localhost:8000
    }

    handle {
        root * /opt/symoneural/frontend/dist
        file_server
        try_files {path} /index.html
    }

    log {
        output file /var/log/caddy/symoneural_access.log
        format single_field common_log
    }
}

:8443 {
    respond "SyMoNeuRaL Router HTTPS passthrough active" 200
}
```

Reload:

```bash
sudo systemctl reload caddy
```

## Firewall (ufw)

```bash
sudo ufw enable
sudo ufw allow 22
sudo ufw allow 80
sudo ufw allow 443
sudo ufw status
```

## Router

- Set router admin HTTPS port → `8443`
- Forward 80 → server
- Forward 443 → server

## Backups

```bash
sudo tar -czvf symoneural_backup_$(date +%F).tar.gz /opt/symoneural/backend/symoneural.db /opt/symoneural/backend/app/sd/sd_output /opt/symoneural/backend/.env /etc/caddy/Caddyfile
```

## Zero‑Downtime Updates

```bash
cd /opt/symoneural/backend
git pull
sudo systemctl restart symoneural
sudo systemctl reload caddy
```
