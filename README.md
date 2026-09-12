# SyMoNeuRaL

SyMoNeuRaL is an AI‑driven web platform with:

- **Project 1 – Backend Core** (FastAPI + Uvicorn)
- **Project 2 – Layout Engine** (JSON‑driven UI + theming)
- **Project 3 – Auth + Credits** (JWT auth + usage accounting)
- **Project 4 – Stable Diffusion Pipeline** (GPU image generation)
- **Project 5 – Deploy** (systemd + Caddy + DNS)
- **Debian Trixie Setup** (OS configuration for the server)

This repository is structured so you can:
1. Run the backend locally
2. Deploy it on a Debian Trixie server
3. Extend it with more models, layouts, or services

## The Framework

The architectural idiom this system had already written five times, now named
and built: **one record, several readers, a test asserting they agree.**

- [`THE-FRAMEWORK.md`](THE-FRAMEWORK.md) — what it is and what it replaces
- [`symoneural-canon/`](symoneural-canon/) — the library, seven SyMoNeuRaL
  records, the guards, and the suite

```bash
cd symoneural-canon && ./symon-canon agree
```

## Repo Structure (suggested)

```text
.
├── backend/          # FastAPI application (app/, requirements.txt, etc.)
├── frontend/         # (Future) Web UI
├── docs/             # All architecture & setup docs
│   ├── project1_backend.md
│   ├── project2_layout_engine.md
│   ├── project3_auth_credits.md
│   ├── project4_sd_pipeline.md
│   ├── project5_deploy.md
│   └── debian_trixie_setup.md
└── README.md
```

## Quick Start (Local Dev)

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

uvicorn app.main:app --reload --port 8000
```

Then open:

- http://localhost:8000        – health
- http://localhost:8000/docs   – interactive API docs

## Documentation

All details for each project are in the [`docs/`](docs/) folder:

- [Project 1 – Backend Core](docs/project1_backend.md)
- [Project 2 – Layout Engine](docs/project2_layout_engine.md)
- [Project 3 – Auth + Credits](docs/project3_auth_credits.md)
- [Project 4 – Stable Diffusion Pipeline](docs/project4_sd_pipeline.md)
- [Project 5 – Deploy](docs/project5_deploy.md)
- [Debian Trixie Setup](docs/debian_trixie_setup.md)
