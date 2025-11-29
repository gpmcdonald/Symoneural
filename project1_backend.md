# Project 1 – CreateBackendSyMoNeuRaL (Backend Core)

Project 1 sets up the **entire backend foundation** for SyMoNeuRaL.

## Goals

- FastAPI backend skeleton
- Health + root endpoints
- Static file serving (demo reel)
- SyMon AI stub endpoint
- Logging, config, CORS
- Clean integration point for Projects 2–4

## Directory Structure (backend)

```text
backend/
└── app/
    ├── __init__.py
    ├── main.py
    ├── config.py
    ├── logger.py
    ├── router_root.py
    ├── router_demo.py
    ├── router_symon.py
    ├── static/
    │   └── demo_reel/
    └── templates/      # optional
```

## Key Files

### `app/config.py`

```python
from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "SyMoNeuRaL Backend"
    debug: bool = True
    version: str = "1.0.0"
    allow_origins: list[str] = ["*"]

    class Config:
        env_file = ".env"

settings = Settings()
```

### `app/logger.py`

```python
import logging
from logging.handlers import RotatingFileHandler

def get_logger(name="symoneural"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    handler = RotatingFileHandler(
        "symoneural.log",
        maxBytes=5*1024*1024,
        backupCount=3
    )
    fmt = logging.Formatter("[%(asctime)s] [%(levelname)s] %(message)s")
    handler.setFormatter(fmt)

    if not logger.handlers:
        logger.addHandler(handler)

    return logger
```

### `app/router_root.py`

```python
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def root():
    return {"status": "ok", "message": "Welcome to SyMoNeuRaL Backend"}
```

### `app/router_demo.py`

```python
from fastapi import APIRouter
from fastapi.responses import FileResponse
from pathlib import Path

router = APIRouter()
DEMO_PATH = Path(__file__).parent / "static" / "demo_reel"

@router.get("/demo/list")
async def list_demos():
    return {"files": [f.name for f in DEMO_PATH.iterdir() if f.is_file()]}

@router.get("/demo/{name}")
async def get_demo(name: str):
    file_path = DEMO_PATH / name
    if not file_path.exists():
        return {"error": "not found"}
    return FileResponse(str(file_path))
```

### `app/router_symon.py` (stub)

```python
from fastapi import APIRouter
import time

router = APIRouter()

@router.post("/symon/ask")
async def symon_ask(payload: dict):
    question = payload.get("question", "")
    return {
        "answer": f"[SyMon Stub] You asked: {question}",
        "timestamp": time.time(),
    }
```

### `app/main.py`

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .config import settings
from .router_root import router as root_router
from .router_demo import router as demo_router
from .router_symon import router as symon_router

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    debug=settings.debug,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(root_router)
app.include_router(demo_router, prefix="/api")
app.include_router(symon_router, prefix="/api")

@app.get("/health")
async def health():
    return {"status": "ok"}
```

## Run Locally

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install fastapi uvicorn python-dotenv
uvicorn app.main:app --reload --port 8000
```

Then hit:

- `GET /` → basic info  
- `GET /health` → health check  
- `GET /api/demo/list` → demo files  
- `POST /api/symon/ask` → SyMon stub
