# symoneural-api Stage 2A Target Scaffold

## Status

`Source scaffold — not Built or Verified`

The dependency-free mock control plane in `development/mock-control-plane/` exists only to exercise the contract shape safely before controlled FastAPI/Pydantic dependencies are ready.

The production target remains FastAPI + Pydantic + HTTPX + MCP + selected ASGI server through controlled source records.

## Initial Contract

- `GET /v1/health`
- `GET /v1/status`
- `GET /v1/capabilities`
- SSE event envelope under `/v1/streams/...`
- jobs/errors/auth/MCP additions follow the Stage 2A workflow
