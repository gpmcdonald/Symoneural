#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PORT="${SYMO_DEMO_PORT:-18766}"
python3 "$ROOT/development/mock-control-plane/mock_server.py" --port "$PORT" >"/tmp/symoneural-mock-$PORT.log" 2>&1 &
PID=$!
cleanup(){ kill "$PID" 2>/dev/null || true; wait "$PID" 2>/dev/null || true; }
trap cleanup EXIT
for i in $(seq 1 50); do if python3 "$ROOT/development/symoneural-cli/symo_cli.py" --base "http://127.0.0.1:$PORT" health >/dev/null 2>&1; then break; fi; sleep .05; done
python3 "$ROOT/development/symoneural-cli/symo_cli.py" --base "http://127.0.0.1:$PORT" health
python3 "$ROOT/development/symoneural-cli/symo_cli.py" --base "http://127.0.0.1:$PORT" status
python3 "$ROOT/development/symoneural-cli/symo_cli.py" --base "http://127.0.0.1:$PORT" stream
python3 -m unittest discover -s "$ROOT/development/tests" -v
echo "Contract slice demo: PASS (mock only; not production Core Bring-Up)."
