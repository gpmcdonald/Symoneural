"""The several readers.

A reader is a small typed view onto one record, written for one question.  Its
defining property is negative: it refuses rather than guesses.

The example the project already learned this from: `ports.delegated()` will not
report a surface as delegated when its port is unknown, because that would 404
a live surface and look like a routing bug.  The wrong answer was not merely
wrong, it was wrong in a way that sent the operator to the wrong subsystem.

So readers here return one of three things and never blur them:

    a value            the record answers the question
    a refusal          the record declares it does not know  (raises Refused)
    a documented None  the question does not apply to that row
"""

from __future__ import annotations

from typing import Callable, Iterable

from .canon import Canon
from .cells import Cell
from .errors import Refused
from .record import Row


class Reader:
    """Base class for a record-specific reader."""

    record_name: str = ""

    def __init__(self, canon: Canon):
        if not self.record_name:
            raise NotImplementedError(f"{type(self).__name__} must set record_name")
        self.canon = canon
        self.record = canon[self.record_name]

    # -- plumbing -------------------------------------------------------

    def __iter__(self) -> Iterable[Row]:
        return iter(self.record)

    def __len__(self) -> int:
        return len(self.record)

    def keys(self) -> list[str]:
        return self.record.keys()

    def row(self, key: str) -> Row:
        return self.record.by_key(key)

    def cell(self, key: str, column: str) -> Cell:
        return self.record.by_key(key)[column]

    def must(self, key: str, column: str) -> str:
        """The value, or a refusal naming the row and column."""
        return self.cell(key, column).value

    def maybe(self, key: str, column: str) -> str | None:
        return self.cell(key, column).or_none()

    # -- shared question shapes ------------------------------------------

    def known(self, column: str) -> list[Row]:
        return [r for r in self.record if r[column].known]

    def unknown(self, column: str) -> list[Row]:
        """Rows where the answer is declared PENDING — the open questions."""
        return [r for r in self.record if r[column].pending]

    def group(self, column: str) -> dict[str, list[Row]]:
        """Group by a column.  Unknown cells group under their state, not ''."""
        out: dict[str, list[Row]] = {}
        for r in self.record:
            cell = r[column]
            bucket = cell.value if cell.known else ("PENDING" if cell.pending else "—")
            out.setdefault(bucket, []).append(r)
        return out

    def count_where(self, predicate: Callable[[Row], bool]) -> int:
        return sum(1 for r in self.record if predicate(r))

    def refuse(self, why: str) -> "Refused":
        return Refused(f"{self.record_name}: {why}")
