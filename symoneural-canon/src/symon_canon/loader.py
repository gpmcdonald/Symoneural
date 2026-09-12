"""Finding a canon on disk.

A *canon instance* is a directory that declares its own schemas, readers,
guards and views next to the records they describe:

    canon/
      __init__.py     exports SCHEMAS, GUARDS, VIEWS
      schemas.py      the shape of each record
      readers.py      the several readers, which refuse rather than guess
      guards.py       the rules, each with a negative control
      views.py        the renderings
      records/*.tsv   the one record per fact
      views/*.md      generated, checked, never hand-edited
"""

from __future__ import annotations

import importlib
import sys
from dataclasses import dataclass
from pathlib import Path

from .canon import Canon
from .guard import Guard
from .render import View
from .schema import Schema


@dataclass
class Instance:
    root: Path
    schemas: list[Schema]
    guards: list[Guard]
    views: list[View]

    @property
    def records_dir(self) -> Path:
        return self.root / "records"

    def load(self) -> Canon:
        return Canon.load(self.records_dir, self.schemas)


def find_canon(start: Path | None = None) -> Path:
    """Walk up from `start` looking for a directory holding a canon."""
    here = (start or Path.cwd()).resolve()
    for candidate in [here, *here.parents]:
        for name in ("canon", "."):
            d = (candidate / name).resolve()
            if (d / "records").is_dir() and (d / "schemas.py").is_file():
                return d
    raise FileNotFoundError(
        "no canon found. Looked for a directory containing schemas.py and "
        "records/ at or above " + str(here)
    )


def load_instance(root: Path) -> Instance:
    root = root.resolve()
    parent = str(root.parent)
    if parent not in sys.path:
        sys.path.insert(0, parent)
    module = importlib.import_module(root.name)
    importlib.reload(module)
    missing = [n for n in ("SCHEMAS", "GUARDS", "VIEWS") if not hasattr(module, n)]
    if missing:
        raise AttributeError(
            f"{root/'__init__.py'} does not export {', '.join(missing)}"
        )
    return Instance(root, list(module.SCHEMAS), list(module.GUARDS), list(module.VIEWS))
