# Project 2 – SyMoNeuRaLLayoutEngine

Project 2 adds a **JSON‑driven layout and theme engine** so the frontend can be built dynamically from server‑side layout descriptions.

## Concepts

- **Layout Presets**: rows/columns, sections, which components go where.
- **Components**: `HeroBanner`, `CallToAction`, `DemoReel`, etc.
- **Themes**: colors, typography, radius, shadows.
- **Actions**: JSON instructions that mutate layout/theme.

Core transform:

```text
base_state + actions → final_state
```

## Files

```text
backend/app/layout_engine/
├── __init__.py
├── engine.py
├── loader.py
├── actions.py
└── presets/
    ├── landing.json
    ├── components.json
    ├── theme_default.json
    └── theme_hurricanes.json
```

## Example Presets

### `presets/landing.json`

```json
{
  "page": "landing",
  "presets": {
    "two_column": {
      "rows": [
        {
          "id": "hero-row",
          "cols": [
            { "id": "hero-main", "width": 8, "components": ["hero-banner"] },
            { "id": "hero-side", "width": 4, "components": ["cta-card"] }
          ]
        }
      ]
    },
    "single_column": {
      "rows": [
        {
          "id": "hero-row",
          "cols": [
            { "id": "hero-main", "width": 12, "components": ["hero-banner", "cta-card"] }
          ]
        }
      ]
    }
  },
  "defaultPreset": "two_column"
}
```

### `presets/components.json`

```json
{
  "components": [
    {
      "id": "hero-banner",
      "type": "HeroBanner",
      "props": {
        "title": "SyMoNeuRaL",
        "subtitle": "AI-native layout engine",
        "background": "dark"
      }
    },
    {
      "id": "cta-card",
      "type": "CallToAction",
      "props": {
        "label": "Get Started",
        "style": "primary"
      }
    }
  ]
}
```

### `presets/theme_hurricanes.json`

```json
{
  "name": "HurricanesDark",
  "palette": {
    "primary": "#CC0000",
    "secondary": "#111827",
    "background": "#020617",
    "text": "#E5E7EB"
  },
  "typography": {
    "headingFont": "Inter",
    "bodyFont": "Inter",
    "scale": 1.25
  },
  "radius": "md",
  "shadows": "soft"
}
```

## Core Engine (`engine.py`)

```python
from __future__ import annotations
from copy import deepcopy
from typing import Any, Dict, List, Optional, TypedDict, Literal

OpType = Literal[
    "setTheme",
    "swapLayoutPreset",
    "updateComponentProps",
    "toggleComponent",
]

class Action(TypedDict, total=False):
    op: OpType
    target: Optional[str]
    value: Any

State = Dict[str, Any]

def apply_actions(state: State, actions: List[Action]) -> State:
    new_state = deepcopy(state)
    for action in actions:
        new_state = apply_action(new_state, action)
    return new_state

def apply_action(state: State, action: Action) -> State:
    op = action.get("op")

    if op == "setTheme":
        return _op_set_theme(state, action)
    if op == "swapLayoutPreset":
        return _op_swap_layout_preset(state, action)
    if op == "updateComponentProps":
        return _op_update_component_props(state, action)
    if op == "toggleComponent":
        return _op_toggle_component(state, action)

    return deepcopy(state)
```

…and the op implementations (`_op_set_theme`, `_op_swap_layout_preset`, etc.) mutate the in‑memory state.

## Loader & API

### `loader.py`

```python
import json
from pathlib import Path

BASE = Path(__file__).parent / "presets"

def load_json(name: str):
    path = BASE / name
    return json.loads(path.read_text())

def load_base_state():
    layout = load_json("landing.json")
    components = load_json("components.json")["components"]
    themes = {
        "Default": load_json("theme_default.json"),
        "HurricanesDark": load_json("theme_hurricanes.json"),
    }

    return {
        "page": "landing",
        "components": components,
        "themes": themes,
        "currentTheme": "Default",
        "theme": themes["Default"],
        "layoutPresets": layout["presets"],
        "currentPreset": layout["defaultPreset"],
        "layout": layout["presets"][layout["defaultPreset"]],
    }
```

### Layout API (`router_layout.py`)

```python
from fastapi import APIRouter
from app.layout_engine.engine import apply_actions
from app.layout_engine.loader import load_base_state

router = APIRouter()

@router.post("/layout/render")
async def render_layout(payload: dict):
    actions = payload.get("actions", [])
    base = load_base_state()
    final = apply_actions(base, actions)
    return final
```

Mount in `app.main`:

```python
from app.layout_engine.router_layout import router as layout_router
app.include_router(layout_router, prefix="/api")
```

Example request:

```json
{
  "actions": [
    { "op": "setTheme", "value": "HurricanesDark" },
    { "op": "swapLayoutPreset", "value": "single_column" },
    {
      "op": "updateComponentProps",
      "target": "hero-banner",
      "value": { "title": "New Title" }
    }
  ]
}
```
