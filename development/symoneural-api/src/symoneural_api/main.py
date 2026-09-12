from fastapi import FastAPI
from .models import HealthResponse, StatusResponse
app=FastAPI(title='SyMoNeuRaL API',version='0.0.0-stage2a-scaffold',redoc_url=None)
@app.get('/v1/health',response_model=HealthResponse)
async def health(): return HealthResponse()
@app.get('/v1/status',response_model=StatusResponse)
async def status(): return StatusResponse(runtimes={})
