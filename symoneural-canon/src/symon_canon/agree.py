"""The test asserting they agree.

One entry point that runs the whole idiom:

    1. every record parses against its schema
    2. every cell is a legal value, every reference resolves
    3. every guard passes
    4. every guard has been proven able to fail
    5. every generated view is byte-identical to what the record produces

Any one of those failing is the same kind of event: the record and something
that claims to reflect it have drifted apart.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from .guard import Violation, control_count, prove, run
from . import render
from .canon import Canon, Finding
from .loader import Instance


@dataclass
class Report:
    validation: list[Finding] = field(default_factory=list)
    violations: list[Violation] = field(default_factory=list)
    proofs: list[Finding] = field(default_factory=list)
    staleness: list[Finding] = field(default_factory=list)
    counts: dict[str, int] = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        return not (self.validation or self.violations or self.proofs or self.staleness)

    def text(self) -> str:
        out: list[str] = []

        def section(title: str, items, empty: str) -> None:
            out.append(f"== {title} ==")
            if not items:
                out.append(f"   {empty}")
            else:
                out.extend(f"   {i}" for i in items)
            out.append("")

        section("records", self.validation,
                f"{self.counts.get('records', 0)} records, "
                f"{self.counts.get('rows', 0)} rows: schema, types and references agree")
        section("guards", self.violations,
                f"{self.counts.get('guards', 0)} guards pass")
        section("negative controls", self.proofs,
                f"{self.counts.get('controls', 0)} controls: every guard was "
                f"watched go red against the defect it claims to catch")
        section("views", self.staleness,
                f"{self.counts.get('views', 0)} views match their records")

        out.append("AGREE: PASS" if self.ok else "AGREE: FAIL")
        return "\n".join(out)


def agree(instance: Instance, canon: Canon | None = None) -> Report:
    canon = canon or instance.load()
    report = Report()
    report.counts = {
        "records": len(instance.schemas),
        "rows": sum(len(r) for r in canon),
        "guards": len(instance.guards),
        "controls": control_count(instance.guards),
        "views": len(instance.views),
    }
    report.validation = canon.validate()
    # Guards read the canon assuming it parsed.  If validation failed, run them
    # anyway — a guard that trips on malformed data is still information — but
    # never let a guard exception masquerade as a pass.
    report.violations = run(canon, instance.guards)
    report.proofs = prove(canon, instance.guards)
    report.staleness = render.check_all(canon, instance.views, instance.root)
    return report
