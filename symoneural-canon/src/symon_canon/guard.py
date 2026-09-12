"""Guards, and the proof that each one can fail.

The invariant this module exists to enforce is the project's own:

    A check that cannot fail is a bug.

So a guard is not just a function.  A guard is a function *plus at least one
negative control*: a described defect, injected into a copy of the canon, which
the guard must catch.  `prove()` runs every control and fails if any guard stays
green against the very defect it claims to detect.

A guard with no control is not a weak guard.  It is a `VacuousGuard` error, and
it fails the suite.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Iterable, Sequence

from .canon import Canon, Finding

Violations = Iterable["Violation"]


@dataclass(frozen=True, order=True)
class Violation:
    guard: str
    record: str
    row: str
    message: str

    def __str__(self) -> str:
        where = f"{self.record}[{self.row}]" if self.row else self.record
        return f"{self.guard:30} {where}: {self.message}"


@dataclass
class Control:
    """A described defect that a guard must catch."""

    describes: str
    inject: Callable[[Canon], None]


class Guard:
    def __init__(self, id: str, says: str, fn: Callable[[Canon], Violations]):
        self.id = id
        self.says = says
        self.fn = fn
        self.controls: list[Control] = []

    def __call__(self, canon: Canon) -> list[Violation]:
        return sorted(self.fn(canon))

    def control(self, describes: str) -> Callable:
        def deco(fn: Callable[[Canon], None]) -> Callable[[Canon], None]:
            self.controls.append(Control(describes, fn))
            return fn
        return deco

    def violation(self, record: str, row: str, message: str) -> Violation:
        return Violation(self.id, record, row, message)

    def __repr__(self) -> str:
        return f"<Guard {self.id} controls={len(self.controls)}>"


_REGISTRY: list[Guard] = []


def guard(id: str, says: str) -> Callable[[Callable[[Canon], Violations]], Guard]:
    """Declare a guard.

    `says` is the sentence the guard enforces, in the operator's words.  It is
    printed on violation, so it has to be true, not aspirational.
    """
    def deco(fn: Callable[[Canon], Violations]) -> Guard:
        g = Guard(id, says, fn)
        _REGISTRY.append(g)
        return g
    return deco


def registered() -> list[Guard]:
    return list(_REGISTRY)


def run(canon: Canon, guards: Sequence[Guard]) -> list[Violation]:
    out: list[Violation] = []
    for g in guards:
        out += g(canon)
    return sorted(out)


def prove(canon: Canon, guards: Sequence[Guard]) -> list[Finding]:
    """Run every negative control.  Findings mean the guard is not real."""
    findings: list[Finding] = []
    for g in guards:
        if not g.controls:
            findings.append(Finding(
                "vacuous-guard", "guards", g.id, "",
                "declares no negative control. A check nobody has watched go "
                "red is not evidence",
            ))
            continue
        baseline = set(g(canon))
        for control in g.controls:
            probe_canon = canon.copy()
            try:
                control.inject(probe_canon)
            except Exception as exc:                  # noqa: BLE001
                findings.append(Finding(
                    "control-broken", "guards", g.id, "",
                    f"control {control.describes!r} could not be injected: "
                    f"{type(exc).__name__}: {exc}",
                ))
                continue
            caught = set(g(probe_canon)) - baseline
            if not caught:
                findings.append(Finding(
                    "control-failed", "guards", g.id, "",
                    f"stayed green against {control.describes!r}. Either the "
                    f"control is wrong or the guard is",
                ))
    return sorted(findings)


def control_count(guards: Sequence[Guard]) -> int:
    return sum(len(g.controls) for g in guards)
