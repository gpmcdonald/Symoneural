# Project 4 – SyMoNeuRaLStableDiffusionPipeline

Project 4 adds a **GPU Stable Diffusion pipeline**:

- SDXL + SD1.5 via diffusers
- Job queue and worker
- Image storage
- Credit‑gated generation
- Async, non‑blocking design

## Directory

```text
backend/app/sd/
├── __init__.py
├── sd_models.py
├── sd_queue.py
├── sd_worker.py
├── sd_router.py
├── sd_database.py
└── sd_output/
```

## SD Job Model (`sd_database.py`)

```python
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from app.auth.database import Base

class SDJob(Base):
    __tablename__ = "sd_jobs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    prompt = Column(String)
    negative_prompt = Column(String)
    status = Column(String, default="queued")
    image_path = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    error_message = Column(String, nullable=True)

    user = relationship("User")
```

## Model Manager (`sd_models.py`)

```python
import torch
from diffusers import StableDiffusionPipeline, StableDiffusionXLPipeline

class SDModelManager:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.sdxl = None
        self.sd15 = None

    def load_sdxl(self):
        if self.sdxl is None:
            self.sdxl = StableDiffusionXLPipeline.from_pretrained(
                "stabilityai/stable-diffusion-xl-base-1.0",
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
            ).to(self.device)
        return self.sdxl

    def load_sd15(self):
        if self.sd15 is None:
            self.sd15 = StableDiffusionPipeline.from_pretrained(
                "runwayml/stable-diffusion-v1-5",
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
            ).to(self.device)
        return self.sd15

sd_models = SDModelManager()
```

## Queue & Worker

### `sd_queue.py`

```python
from queue import Queue
sd_job_queue = Queue()
```

### `sd_worker.py`

```python
import threading
from pathlib import Path
from sqlalchemy.orm import Session

from app.auth.database import SessionLocal
from app.sd.sd_models import sd_models
from app.sd.sd_database import SDJob

OUTPUT_DIR = Path(__file__).parent / "sd_output"
OUTPUT_DIR.mkdir(exist_ok=True)

def process_sd_job(job_id: int):
    db: Session = SessionLocal()
    job = db.query(SDJob).filter(SDJob.id == job_id).first()
    if not job:
        return

    job.status = "processing"
    db.commit()

    try:
        pipe = sd_models.load_sdxl()
        image = pipe(
            prompt=job.prompt,
            negative_prompt=job.negative_prompt,
        ).images[0]

        file_path = OUTPUT_DIR / f"{job_id}.png"
        image.save(file_path)

        job.status = "done"
        job.image_path = str(file_path)
        db.commit()
    except Exception as e:
        job.status = "error"
        job.error_message = str(e)
        db.commit()
    finally:
        db.close()

def sd_worker_loop(queue):
    while True:
        job_id = queue.get()
        process_sd_job(job_id)
        queue.task_done()

def start_sd_worker(queue):
    t = threading.Thread(target=sd_worker_loop, args=(queue,), daemon=True)
    t.start()
```

## API Router (`sd_router.py`)

```python
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pathlib import Path

from app.auth.database import get_db
from app.auth.auth_utils import get_current_user
from app.auth.credits import deduct_credits
from app.sd.sd_database import SDJob
from app.sd.sd_queue import sd_job_queue

router = APIRouter()
COST_PER_IMAGE = 3

@router.post("/generate")
def generate_image(payload: dict,
                   user = Depends(get_current_user),
                   db: Session = Depends(get_db)):

    prompt = payload.get("prompt", "")
    negative = payload.get("negative", "")

    if not prompt:
        raise HTTPException(400, "Prompt required.")

    deduct_credits(db, user, COST_PER_IMAGE, "Stable Diffusion Generation")

    job = SDJob(user_id=user.id, prompt=prompt, negative_prompt=negative)
    db.add(job)
    db.commit()
    db.refresh(job)

    sd_job_queue.put(job.id)
    return {"job_id": job.id, "status": "queued"}

@router.get("/status/{job_id}")
def sd_status(job_id: int, db: Session = Depends(get_db)):
    job = db.query(SDJob).filter(SDJob.id == job_id).first()
    if not job:
        raise HTTPException(404, "Job not found")
    return {
        "job_id": job.id,
        "status": job.status,
        "image_path": job.image_path,
        "error": job.error_message,
    }

@router.get("/image/{job_id}")
def sd_image(job_id: int):
    path = Path(__file__).parent / "sd_output" / f"{job_id}.png"
    if not path.exists():
        raise HTTPException(404, "Image not available")
    from fastapi.responses import FileResponse
    return FileResponse(str(path))
```

## Mount in `app.main`

```python
from app.sd.sd_router import router as sd_router
from app.sd.sd_queue import sd_job_queue
from app.sd.sd_worker import start_sd_worker

start_sd_worker(sd_job_queue)
app.include_router(sd_router, prefix="/api/sd")
```
