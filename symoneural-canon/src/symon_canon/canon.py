"""The canon: every record, loaded together, checked against each other.

A single record can be internally consistent and still disagree with its
neighbours.  Cross-record agreement is the part that was never possible when
the pattern was copy-pasted five times, because there was no object that held
all five at once.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence

from .errors import ProbeInView, RecordError
from .probe import PROBES, Reading
from .record import Record, Row
from .schema import Schema, schemas_by_name


@dataclass(frozen=True, order=True)
class Finding:
    """One disagreement.  Ordered so reports are stable."""

    code: str
    record: str
    row: str
    column: str
    message: str

    def __str__(self) -> str:
        where = self.record
        if self.row:
            where += f"[{self.row}]"
        if self.column:
            where += f".{self.column}"
        return f"{self.code:24} {where}: {self.message}"


class Canon:
    """All records, one object."""

    def __init__(
        self,
        schemas: Sequence[Schema],
        records: dict[str, Record],
        root: Path | None = None,
        allow_probes: bool = True,
    ):
        self.schemas = schemas_by_name(schemas)
        self.records = records
        self.root = root
        self._allow_probes = allow_probes

    # -- loading --------------------------------------------------------

    @classmethod
    def load(cls, records_dir: Path, schemas: Sequence[Schema]) -> "Canon":
        loaded: dict[str, Record] = {}
        for schema in schemas:
            loaded[schema.name] = Record.load(schema, records_dir / f"{schema.name}.tsv")
        return cls(schemas, loaded, records_dir)

    def copy(self) -> "Canon":
        return Canon(
            list(self.schemas.values()),
            {n: r.copy() for n, r in self.records.items()},
            self.root,
            self._allow_probes,
        )

    def frozen(self) -> "Canon":
        """A canon that refuses to read the machine.

        Views get this.  A view is a pure function of the record so its output
        is byte-stable and `check` means something.  Anything that reads the
        machine is a *report*, and a report is never written to a checked path.
        """
        c = self.copy()
        c._allow_probes = False
        return c

    # -- access ---------------------------------------------------------

    def __getitem__(self, name: str) -> Record:
        try:
            return self.records[name]
        except KeyError:
            raise RecordError(f"no record named {name!r}") from None

    def __iter__(self):
        return iter(self.records.values())

    def rows(self, name: str) -> list[Row]:
        return list(self[name].rows)

    def measure(self, probe: str) -> Reading:
        if not self._allow_probes:
            raise ProbeInView(
                f"a view asked for measurement {probe!r}. Views are functions of "
                f"the record alone; put this in a report instead"
            )
        return PROBES.read(probe)

    # -- mutation, for negative controls only ---------------------------

    def mutate(self, record: str, key: str, **cells: str) -> "Canon":
        row = self[record].by_key(key)
        for column, text in cells.items():
            row.set(column, text)
        return self

    def add_row(self, record: str, **cells: str) -> "Canon":
        self[record].add(**cells)
        return self

    def drop_row(self, record: str, key: str) -> "Canon":
        self[record].drop(key)
        return self

    # -- validation -----------------------------------------------------

    def validate(self) -> list[Finding]:
        findings: list[Finding] = []
        for record in self.records.values():
            findings += self._validate_record(record)
        findings += self._validate_refs()
        return sorted(findings)

    def _validate_record(self, record: Record) -> list[Finding]:
        schema = record.schema
        out: list[Finding] = []
        seen: dict[str, dict[str, str]] = {c.name: {} for c in schema.stored if c.unique}

        for row in record:
            for col in schema.stored:
                cell = row[col.name]

                if col.required and not cell.known:
                    out.append(Finding(
                        "required-missing", schema.name, row.key, col.name,
                        "required, but " + ("declared PENDING" if cell.pending else "blank"),
                    ))
                    continue

                if col.declare and cell.absent:
                    out.append(Finding(
                        "silent-hole", schema.name, row.key, col.name,
                        "blank. This column must carry a value or say PENDING — "
                        "not knowing is a fact and has to be recorded as one",
                    ))
                    continue

                if not cell.known:
                    continue

                values = cell.as_list(col.multi) if col.multi else [cell.value]
                for v in values:
                    if col.ref:
                        continue          # refs checked after every record is loaded
                    complaint = col.check_text(v)
                    if complaint:
                        out.append(Finding(
                            "bad-value", schema.name, row.key, col.name, complaint
                        ))

                if col.unique:
                    prior = seen[col.name].get(cell.value)
                    if prior is not None:
                        out.append(Finding(
                            "not-unique", schema.name, row.key, col.name,
                            f"{cell.value!r} already used by row {prior!r}",
                        ))
                    else:
                        seen[col.name][cell.value] = row.key
        return out

    def _validate_refs(self) -> list[Finding]:
        out: list[Finding] = []
        for record in self.records.values():
            for col, target_name, target_col in record.schema.refs():
                if target_name not in self.records:
                    out.append(Finding(
                        "dangling-record", record.schema.name, "", col.name,
                        f"references record {target_name!r}, which is not in the canon",
                    ))
                    continue
                target = self[target_name]
                if target.schema.key != target_col:
                    out.append(Finding(
                        "bad-ref", record.schema.name, "", col.name,
                        f"references {target_name}.{target_col}, "
                        f"but that record is keyed by {target.schema.key}",
                    ))
                    continue
                known = set(target.keys())
                for row in record:
                    cell = row[col.name]
                    if not cell.known:
                        continue
                    values = cell.as_list(col.multi) if col.multi else [cell.value]
                    for v in values:
                        if v not in known:
                            out.append(Finding(
                                "dangling-ref", record.schema.name, row.key, col.name,
                                f"{v!r} is not a row of {target_name}",
                            ))
        return out

    # -- the open-questions report --------------------------------------

    def pending(self) -> list[Finding]:
        """Every declared unknown in the canon, as findings.

        This is the generated form of a hand-written "decisions only you can
        make" list.  It cannot drift, because it *is* the record.
        """
        out: list[Finding] = []
        for record in self.records.values():
            for row in record:
                for col in record.schema.stored:
                    if row[col.name].pending:
                        out.append(Finding(
                            "pending", record.schema.name, row.key, col.name,
                            col.doc or "declared unknown",
                        ))
        return sorted(out)

    def stats(self) -> dict[str, tuple[int, int, int]]:
        """record -> (rows, known cells, pending cells)"""
        out = {}
        for record in self.records.values():
            known = pending = 0
            for row in record:
                for col in record.schema.stored:
                    cell = row[col.name]
                    known += cell.known
                    pending += cell.pending
            out[record.schema.name] = (len(record), known, pending)
        return out


def findings_text(findings: Iterable[Finding]) -> str:
    return "\n".join(str(f) for f in findings)
