"""Loading and holding one record.

The record is a tab-separated file, hand-maintained and machine-readable.  It is
loaded strictly: a header that does not match the schema is a structural error,
not something to be reconciled by column name at read time.  Loose loaders are
how two readers end up disagreeing about the same file.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterator

from .cells import Cell
from .errors import RecordError
from .schema import Schema


@dataclass
class Row:
    schema: Schema
    number: int                      # 1-based line number in the file
    cells: dict[str, Cell]

    @property
    def key(self) -> str:
        return self.cells[self.schema.key].raw.strip()

    def __getitem__(self, column: str) -> Cell:
        try:
            return self.cells[column]
        except KeyError:
            raise RecordError(
                f"{self.schema.name}: no column {column!r} "
                f"(measured columns are read with canon.measure())"
            ) from None

    def get(self, column: str) -> Cell:
        return self[column]

    def raw(self) -> list[str]:
        return [self.cells[c.name].raw for c in self.schema.stored]

    def copy(self) -> "Row":
        return Row(self.schema, self.number, dict(self.cells))

    def set(self, column: str, text: str) -> None:
        """Mutate in place.  Used only by negative controls, on a copy."""
        self.schema.column(column)   # raises if undeclared
        self.cells[column] = Cell(self.schema.name, self.key, column, text)

    def as_dict(self) -> dict[str, str]:
        return {name: cell.raw for name, cell in self.cells.items()}

    def __repr__(self) -> str:
        return f"<Row {self.schema.name}[{self.key}]>"


class Record:
    """One loaded record file."""

    def __init__(self, schema: Schema, rows: list[Row], path: Path | None = None):
        self.schema = schema
        self.rows = rows
        self.path = path

    # -- construction ---------------------------------------------------

    @classmethod
    def parse(cls, schema: Schema, text: str, path: Path | None = None) -> "Record":
        lines = [ln for ln in text.replace("\r\n", "\n").split("\n")]
        while lines and not lines[-1].strip():
            lines.pop()
        if not lines:
            raise RecordError(f"{schema.name}: file is empty")

        header = lines[0].split("\t")
        expected = schema.header
        # Checked before the generic header comparison so that storing a
        # measurement gets the message it deserves rather than "header
        # mismatch", which would send the reader to fix the wrong thing.
        for col in schema.measured:
            if col.name in header:
                raise RecordError(
                    f"{schema.name}: column {col.name!r} is a measurement and must "
                    f"not be stored in the record — it is read from probe "
                    f"{col.probe!r} at report time, so a stale figure is impossible"
                )
        if header != expected:
            raise RecordError(
                f"{schema.name}: header does not match schema\n"
                f"  file:   {header}\n"
                f"  schema: {expected}"
            )

        rows: list[Row] = []
        for n, line in enumerate(lines[1:], start=2):
            if not line.strip():
                continue
            fields = line.split("\t")
            if len(fields) != len(expected):
                raise RecordError(
                    f"{schema.name}: line {n} has {len(fields)} fields, "
                    f"expected {len(expected)}"
                )
            key_text = fields[expected.index(schema.key)].strip()
            cells = {
                name: Cell(schema.name, key_text, name, value)
                for name, value in zip(expected, fields)
            }
            rows.append(Row(schema, n, cells))
        return cls(schema, rows, path)

    @classmethod
    def load(cls, schema: Schema, path: Path) -> "Record":
        if not path.exists():
            raise RecordError(f"{schema.name}: no record at {path}")
        return cls.parse(schema, path.read_text(encoding="utf-8"), path)

    def copy(self) -> "Record":
        return Record(self.schema, [r.copy() for r in self.rows], self.path)

    # -- reading --------------------------------------------------------

    def __iter__(self) -> Iterator[Row]:
        return iter(self.rows)

    def __len__(self) -> int:
        return len(self.rows)

    def keys(self) -> list[str]:
        return [r.key for r in self.rows]

    def by_key(self, key: str) -> Row:
        for r in self.rows:
            if r.key == key:
                return r
        raise RecordError(f"{self.schema.name}: no row keyed {key!r}")

    def has(self, key: str) -> bool:
        return any(r.key == key for r in self.rows)

    def where(self, **equals: str) -> list[Row]:
        """Rows whose named columns *are known to be* these values.

        A PENDING cell never matches, including against PENDING — asking for
        rows where Status is PENDING is asking a different question, spelled
        `pending_in()`.
        """
        out = []
        for r in self.rows:
            if all(r[col].is_(val) for col, val in equals.items()):
                out.append(r)
        return out

    def pending_in(self, column: str) -> list[Row]:
        return [r for r in self.rows if r[column].pending]

    def column(self, name: str) -> list[Cell]:
        return [r[name] for r in self.rows]

    def sorted_by(self, column: str) -> list[Row]:
        return sorted(self.rows, key=lambda r: r[column].or_("~~~"))

    # -- writing --------------------------------------------------------

    def to_text(self) -> str:
        out = ["\t".join(self.schema.header)]
        out += ["\t".join(r.raw()) for r in self.rows]
        return "\n".join(out) + "\n"

    def add(self, **cells: str) -> Row:
        """Append a row.  Used by negative controls."""
        full = {name: cells.get(name, "") for name in self.schema.header}
        key_text = full[self.schema.key]
        row = Row(
            self.schema,
            len(self.rows) + 2,
            {n: Cell(self.schema.name, key_text, n, v) for n, v in full.items()},
        )
        self.rows.append(row)
        return row

    def drop(self, key: str) -> None:
        self.rows = [r for r in self.rows if r.key != key]

    def __repr__(self) -> str:
        return f"<Record {self.schema.name} rows={len(self.rows)}>"
