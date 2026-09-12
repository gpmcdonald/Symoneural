"""The three-valued cell.

A cell is in exactly one of three states, and the distinction between the last
two is the whole reason this framework exists:

    VALUE    the record carries an answer
    PENDING  the record declares that nobody knows yet
    ABSENT   the column does not apply to this row

"We have not checked" and "this does not apply" are different facts.  A reader
that returns "" for both has thrown away the only information the operator
needed.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable

from .errors import Refused

#: Tokens a record may use to say "declared unknown".  Both appear in the
#: existing SyMoNeuRaL v6 records (`config/source-locks.tsv` uses PENDING for
#: unverified digests and TBD for unselected releases).
PENDING_TOKENS = ("PENDING", "TBD")

VALUE = "value"
PENDING = "pending"
ABSENT = "absent"


@dataclass(frozen=True)
class Cell:
    """One cell, aware of where it came from so refusals can name it."""

    record: str
    row: str
    column: str
    raw: str

    # -- state ----------------------------------------------------------

    @property
    def state(self) -> str:
        text = self.raw.strip()
        if not text:
            return ABSENT
        if text in PENDING_TOKENS:
            return PENDING
        return VALUE

    @property
    def known(self) -> bool:
        return self.state == VALUE

    @property
    def pending(self) -> bool:
        return self.state == PENDING

    @property
    def absent(self) -> bool:
        return self.state == ABSENT

    def __bool__(self) -> bool:  # `if cell:` reads as "has a known value"
        return self.known

    # -- access ---------------------------------------------------------

    @property
    def value(self) -> str:
        """The value, or a refusal that names exactly what is missing."""
        if not self.known:
            why = "declared PENDING" if self.pending else "absent"
            raise Refused(
                f"{self.record}[{self.row}].{self.column} is {why}; "
                f"the reader will not guess"
            )
        return self.raw.strip()

    def or_none(self) -> str | None:
        return self.raw.strip() if self.known else None

    def or_(self, default):
        """Explicit fallback.  Spelled out so it is visible at the call site."""
        return self.raw.strip() if self.known else default

    def as_int(self) -> int:
        return int(self.value)

    def as_list(self, sep: str = ",") -> list[str]:
        if not self.known:
            return []
        return [p.strip() for p in self.raw.split(sep) if p.strip()]

    # -- comparison that never guesses ----------------------------------

    def is_(self, other: str) -> bool:
        """True only when the record actually says so.

        An unknown cell is neither equal nor unequal to anything.  Both `is_`
        and `is_not` return False for it, which forces the caller to handle
        the unknown case rather than falling into an else-branch.
        """
        return self.known and self.value == other

    def is_not(self, other: str) -> bool:
        return self.known and self.value != other

    def in_(self, options: Iterable[str]) -> bool:
        return self.known and self.value in set(options)

    def matches(self, pattern: str) -> bool:
        return self.known and re.search(pattern, self.value) is not None

    # -- display --------------------------------------------------------

    def display(self, empty: str = "—") -> str:
        """For rendering.  Never raises; PENDING renders as PENDING."""
        if self.absent:
            return empty
        return self.raw.strip()

    def __str__(self) -> str:
        return self.display()
