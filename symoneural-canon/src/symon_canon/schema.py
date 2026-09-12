"""Schema declaration.

A schema is the contract between the one record and its several readers.  It is
written once, in Python, next to the readers that depend on it — not repeated
in prose in three Markdown files.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Sequence

from .errors import SchemaError

KINDS = ("text", "ident", "int", "date", "sha256", "url", "semver")

_KIND_PATTERNS = {
    "ident": r"^[A-Za-z0-9][A-Za-z0-9._/+-]*$",
    "int": r"^-?\d+$",
    "date": r"^\d{4}-\d{2}-\d{2}$",
    "sha256": r"^[0-9a-f]{64}$",
    "url": r"^(https?|git|ssh)://\S+$",
    "semver": r"^\d+(\.\d+)*([.-][A-Za-z0-9.]+)?$",
}


@dataclass(frozen=True)
class Column:
    """One column of one record.

    `required`, `declare` and plain-optional are three different promises:

        required=True   every row carries a known value
        declare=True    every row carries a known value *or* says PENDING;
                        a blank cell is a silent hole and is rejected
        (neither)       the column may legitimately not apply to a row
    """

    name: str
    doc: str = ""
    key: bool = False
    required: bool = False
    declare: bool = False
    unique: bool = False
    enum: tuple[str, ...] | None = None
    pattern: str | None = None
    kind: str = "text"
    ref: str | None = None
    multi: str | None = None          # separator, e.g. "," for multi-valued refs
    measured: bool = False            # read from the machine, never stored
    probe: str | None = None          # which probe supplies it

    def __post_init__(self) -> None:
        if self.kind not in KINDS:
            raise SchemaError(f"{self.name}: unknown kind {self.kind!r}")
        if self.measured:
            if self.required or self.declare or self.key:
                raise SchemaError(
                    f"{self.name}: a measured column cannot be required, "
                    f"declared or a key — it is not in the record at all"
                )
            if not self.probe:
                raise SchemaError(f"{self.name}: measured column needs a probe name")
        if self.ref and self.enum:
            raise SchemaError(f"{self.name}: a column is either a ref or an enum")
        if self.ref and "." not in self.ref:
            raise SchemaError(f"{self.name}: ref must be 'record.Column', got {self.ref!r}")
        if self.key and not (self.required and self.unique):
            raise SchemaError(f"{self.name}: a key column must be required and unique")

    @property
    def effective_pattern(self) -> str | None:
        return self.pattern or _KIND_PATTERNS.get(self.kind)

    def check_text(self, text: str) -> str | None:
        """Return a complaint about one known value, or None."""
        pat = self.effective_pattern
        if pat and not re.fullmatch(pat, text):
            return f"{text!r} does not match {self.kind} form /{pat}/"
        if self.enum and text not in self.enum:
            return f"{text!r} is not one of {', '.join(self.enum)}"
        return None


@dataclass(frozen=True)
class Schema:
    """A record's shape, plus where its rows came from."""

    name: str
    key: str
    columns: tuple[Column, ...]
    doc: str = ""
    source: str = ""                  # provenance of the rows themselves
    readers: tuple[str, ...] = field(default=())

    def __post_init__(self) -> None:
        seen = set()
        for c in self.columns:
            if c.name in seen:
                raise SchemaError(f"{self.name}: duplicate column {c.name}")
            seen.add(c.name)
        if self.key not in seen:
            raise SchemaError(f"{self.name}: key column {self.key!r} is not declared")
        if not self.column(self.key).key:
            raise SchemaError(f"{self.name}: column {self.key!r} must be declared key=True")

    def column(self, name: str) -> Column:
        for c in self.columns:
            if c.name == name:
                return c
        raise SchemaError(f"{self.name}: no column {name!r}")

    @property
    def stored(self) -> tuple[Column, ...]:
        """Columns that live in the file.  Measured columns never do."""
        return tuple(c for c in self.columns if not c.measured)

    @property
    def header(self) -> list[str]:
        return [c.name for c in self.stored]

    @property
    def measured(self) -> tuple[Column, ...]:
        return tuple(c for c in self.columns if c.measured)

    def refs(self) -> list[tuple[Column, str, str]]:
        out = []
        for c in self.columns:
            if c.ref:
                rec, col = c.ref.split(".", 1)
                out.append((c, rec, col))
        return out


def enum_of(*values: str) -> tuple[str, ...]:
    return tuple(values)


def schemas_by_name(schemas: Sequence[Schema]) -> dict[str, Schema]:
    out: dict[str, Schema] = {}
    for s in schemas:
        if s.name in out:
            raise SchemaError(f"duplicate schema {s.name}")
        out[s.name] = s
    return out
