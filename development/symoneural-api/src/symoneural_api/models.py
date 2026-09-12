from __future__ import annotations
from enum import Enum
from typing import Any
from pydantic import BaseModel, Field
class RuntimeState(str, Enum):
    unavailable='unavailable'; ready='ready'; busy='busy'; error='error'
class HealthResponse(BaseModel):
    status: str='ok'; service: str='symoneural-api'
class StatusResponse(BaseModel):
    api_version: str='v1'; mode: str='mock'; runtimes: dict[str, RuntimeState]=Field(default_factory=dict)
class Capability(BaseModel):
    name: str; available: bool; runtime: str|None=None
class ErrorResponse(BaseModel):
    code: str; message: str; detail: dict[str,Any]=Field(default_factory=dict)
