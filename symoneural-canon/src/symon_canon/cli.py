"""symon-canon — the command over the canon."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .guard import Violation, control_count, prove, run
from . import render
from .agree import agree
from .canon import findings_text
from .loader import find_canon, load_instance
from .probe import PROBES


def _instance(args):
    root = Path(args.canon).resolve() if args.canon else find_canon()
    return load_instance(root)


def cmd_validate(args) -> int:
    inst = _instance(args)
    findings = inst.load().validate()
    if findings:
        print(findings_text(findings))
        print(f"VALIDATE: FAIL ({len(findings)})")
        return 1
    print(f"VALIDATE: PASS ({len(inst.schemas)} records)")
    return 0


def cmd_render(args) -> int:
    inst = _instance(args)
    written = render.write_all(inst.load(), inst.views, inst.root)
    for p in written:
        print("wrote", p.relative_to(inst.root))
    print(f"RENDER: {len(written)} written, {len(inst.views) - len(written)} already current")
    return 0


def cmd_check(args) -> int:
    inst = _instance(args)
    findings = render.check_all(inst.load(), inst.views, inst.root)
    if findings:
        print(findings_text(findings))
        print(f"CHECK: FAIL ({len(findings)} stale)")
        return 1
    print(f"CHECK: PASS ({len(inst.views)} views current)")
    return 0


def cmd_guards(args) -> int:
    inst = _instance(args)
    canon = inst.load()
    for g in inst.guards:
        hits = g(canon)
        mark = "FAIL" if hits else "pass"
        print(f"[{mark}] {g.id}")
        print(f"        says: {g.says}")
        print(f"        controls: {len(g.controls)}")
        for h in hits:
            print(f"        ! {h.record}[{h.row}]: {h.message}")
    violations = run(canon, inst.guards)
    print(f"GUARDS: {len(inst.guards) - len({v.guard for v in violations})}"
          f"/{len(inst.guards)} pass, {len(violations)} violations")
    return 1 if violations else 0


def cmd_prove(args) -> int:
    inst = _instance(args)
    findings = prove(inst.load(), inst.guards)
    if findings:
        print(findings_text(findings))
        print(f"PROVE: FAIL ({len(findings)})")
        return 1
    n = control_count(inst.guards)
    print(f"PROVE: PASS ({n} negative controls, every guard watched go red)")
    return 0


def cmd_agree(args) -> int:
    inst = _instance(args)
    report = agree(inst)
    print(report.text())
    return 0 if report.ok else 1


def cmd_pending(args) -> int:
    inst = _instance(args)
    findings = inst.load().pending()
    if args.record:
        findings = [f for f in findings if f.record == args.record]
    current = None
    for f in findings:
        if f.record != current:
            current = f.record
            print(f"\n-- {current} --")
        print(f"  {f.row:<34} {f.column:<20} {f.message}")
    print(f"\nPENDING: {len(findings)} declared unknowns")
    return 0


def cmd_show(args) -> int:
    inst = _instance(args)
    canon = inst.load()
    record = canon[args.record]
    columns = args.columns.split(",") if args.columns else record.schema.header
    rows = record.rows
    if args.where:
        col, _, val = args.where.partition("=")
        rows = [r for r in rows if r[col].is_(val)]
    widths = {c: max(len(c), *(len(r[c].display("")) for r in rows)) if rows else len(c)
              for c in columns}
    print("  ".join(c.ljust(widths[c]) for c in columns))
    print("  ".join("-" * widths[c] for c in columns))
    for r in rows:
        print("  ".join(r[c].display("").ljust(widths[c]) for c in columns))
    print(f"\n{len(rows)} rows")
    return 0


def cmd_schema(args) -> int:
    inst = _instance(args)
    for s in inst.schemas:
        if args.record and s.name != args.record:
            continue
        print(f"\n== {s.name} ==  key={s.key}")
        if s.doc:
            print(f"   {s.doc}")
        if s.source:
            print(f"   rows from: {s.source}")
        for c in s.columns:
            flags = []
            if c.key: flags.append("key")
            if c.required: flags.append("required")
            if c.declare: flags.append("declare-or-PENDING")
            if c.unique: flags.append("unique")
            if c.ref: flags.append(f"->{c.ref}")
            if c.multi: flags.append(f"multi{c.multi!r}")
            if c.enum: flags.append("enum(" + "|".join(c.enum) + ")")
            if c.measured: flags.append(f"MEASURED via {c.probe} (never stored)")
            print(f"   {c.name:<24} {c.kind:<8} {' '.join(flags)}")
            if c.doc:
                print(f"   {'':<24} {c.doc}")
    return 0


def cmd_report(args) -> int:
    """Reports may read the machine.  They are printed, never written."""
    print("== measured on this host, now ==\n")
    for name in PROBES.names():
        reading = PROBES.read(name)
        print(f"  {name:<20} {reading.display()}")
        print(f"  {'':<20} how: {reading.how}")
    print("\nNothing above is stored. A measurement that cannot be taken is "
          "reported as unavailable, never as a remembered number.")
    return 0


def cmd_stats(args) -> int:
    inst = _instance(args)
    canon = inst.load()
    print(f"{'record':<20}{'rows':>6}{'known':>8}{'pending':>9}")
    total = [0, 0, 0]
    for name, (rows, known, pending) in sorted(canon.stats().items()):
        print(f"{name:<20}{rows:>6}{known:>8}{pending:>9}")
        total[0] += rows; total[1] += known; total[2] += pending
    print(f"{'TOTAL':<20}{total[0]:>6}{total[1]:>8}{total[2]:>9}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="symon-canon",
        description="One record. Several readers. A test asserting they agree.",
    )
    p.add_argument("--canon", help="canon directory (default: search upward)")
    sub = p.add_subparsers(dest="command", required=True)

    def add(name, fn, help):
        sp = sub.add_parser(name, help=help)
        sp.set_defaults(fn=fn)
        return sp

    add("validate", cmd_validate, "schema, types and references")
    add("render", cmd_render, "write the generated views")
    add("check", cmd_check, "fail if a view is out of date")
    add("guards", cmd_guards, "run the rules")
    add("prove", cmd_prove, "run every negative control")
    add("agree", cmd_agree, "all of the above — this is the suite")
    add("stats", cmd_stats, "rows, known cells, declared unknowns")
    add("report", cmd_report, "measurements read from this host, now")

    sp = add("pending", cmd_pending, "every declared unknown — the open questions")
    sp.add_argument("--record")

    sp = add("show", cmd_show, "print a record")
    sp.add_argument("record")
    sp.add_argument("--columns")
    sp.add_argument("--where", help="COLUMN=VALUE")

    sp = add("schema", cmd_schema, "print the declared shape of each record")
    sp.add_argument("record", nargs="?")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
