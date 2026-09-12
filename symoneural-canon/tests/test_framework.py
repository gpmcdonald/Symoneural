"""Tests for symon_canon itself.

The framework claims a check that cannot fail is a bug.  That claim applies to
the framework: several tests below build a deliberately broken canon and assert
that the machinery notices.
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from symon_canon import (                                        # noqa: E402
    Canon, Cell, Column, ProbeInView, Record, RecordError, Refused, Schema,
    View,
)
from symon_canon.guard import Guard, prove, run                  # noqa: E402
from symon_canon.render import check_all, write_all              # noqa: E402

PARTS = Schema(
    name="parts",
    key="Part",
    columns=(
        Column("Part", key=True, required=True, unique=True, kind="ident"),
        Column("Kind", declare=True, enum=("bolt", "nut")),
        Column("Weight", kind="int"),
        Column("Wear", measured=True, probe="host.python"),
    ),
)
USES = Schema(
    name="uses",
    key="Use",
    columns=(
        Column("Use", key=True, required=True, unique=True, kind="ident"),
        Column("Part", ref="parts.Part"),
    ),
)

PARTS_TSV = "Part\tKind\tWeight\nm6\tbolt\t12\nm8\tPENDING\t\n"
USES_TSV = "Use\tPart\nbracket\tm6\n"


def build(parts_tsv=PARTS_TSV, uses_tsv=USES_TSV) -> Canon:
    return Canon(
        [PARTS, USES],
        {
            "parts": Record.parse(PARTS, parts_tsv),
            "uses": Record.parse(USES, uses_tsv),
        },
    )


class CellStates(unittest.TestCase):
    def test_three_states_are_distinct(self):
        self.assertTrue(Cell("r", "k", "c", "x").known)
        self.assertTrue(Cell("r", "k", "c", "PENDING").pending)
        self.assertTrue(Cell("r", "k", "c", "TBD").pending)
        self.assertTrue(Cell("r", "k", "c", "  ").absent)

    def test_reader_refuses_rather_than_guessing(self):
        for raw in ("PENDING", ""):
            with self.assertRaises(Refused):
                Cell("parts", "m8", "Kind", raw).value

    def test_refusal_names_the_cell(self):
        with self.assertRaises(Refused) as caught:
            Cell("parts", "m8", "Kind", "PENDING").value
        self.assertIn("parts[m8].Kind", str(caught.exception))

    def test_unknown_is_neither_equal_nor_unequal(self):
        cell = Cell("r", "k", "c", "PENDING")
        self.assertFalse(cell.is_("bolt"))
        self.assertFalse(cell.is_not("bolt"))

    def test_where_never_matches_an_unknown(self):
        canon = build()
        self.assertEqual([], canon["parts"].where(Kind="PENDING"))
        self.assertEqual(1, len(canon["parts"].pending_in("Kind")))


class Loading(unittest.TestCase):
    def test_header_must_match_the_schema(self):
        with self.assertRaises(RecordError) as c:
            Record.parse(PARTS, "Part\tKind\nm6\tbolt\n")
        self.assertIn("header does not match", str(c.exception))

    def test_ragged_row_is_rejected(self):
        with self.assertRaises(RecordError) as c:
            Record.parse(PARTS, PARTS_TSV + "m10\tnut\n")
        self.assertIn("2 fields", str(c.exception))

    def test_a_measurement_may_not_be_stored(self):
        with self.assertRaises(RecordError) as c:
            Record.parse(PARTS, "Part\tKind\tWeight\tWear\nm6\tbolt\t12\t0.1\n")
        self.assertIn("must not be stored", str(c.exception))

    def test_round_trip_is_byte_stable(self):
        self.assertEqual(PARTS_TSV, Record.parse(PARTS, PARTS_TSV).to_text())


class Validation(unittest.TestCase):
    def test_clean_canon_validates(self):
        self.assertEqual([], build().validate())

    def test_bad_enum_is_reported(self):
        canon = build("Part\tKind\tWeight\nm6\twasher\t12\n")
        self.assertEqual(["bad-value"], [f.code for f in canon.validate()])

    def test_bad_type_is_reported(self):
        canon = build("Part\tKind\tWeight\nm6\tbolt\theavy\n")
        self.assertEqual(["bad-value"], [f.code for f in canon.validate()])

    def test_silent_hole_is_reported(self):
        canon = build("Part\tKind\tWeight\nm6\t\t12\n")
        self.assertEqual(["silent-hole"], [f.code for f in canon.validate()])

    def test_duplicate_key_is_reported(self):
        canon = build("Part\tKind\tWeight\nm6\tbolt\t1\nm6\tnut\t2\n")
        self.assertIn("not-unique", [f.code for f in canon.validate()])

    def test_dangling_reference_is_reported(self):
        canon = build(uses_tsv="Use\tPart\nbracket\tm99\n")
        codes = [f.code for f in canon.validate()]
        self.assertEqual(["dangling-ref"], codes)

    def test_pending_is_listed_as_an_open_question(self):
        self.assertEqual(
            [("parts", "m8", "Kind")],
            [(f.record, f.row, f.column) for f in build().pending()],
        )


class Guards(unittest.TestCase):
    @staticmethod
    def _heavy() -> Guard:
        """A fresh guard per test, so control registration does not leak."""
        holder = {}

        def fn(canon):
            for row in canon["parts"]:
                if row["Weight"].known and row["Weight"].as_int() > 100:
                    yield holder["g"].violation("parts", row.key, "too heavy")

        holder["g"] = Guard("no-heavy-parts", "No part weighs more than 100.", fn)
        return holder["g"]

    def test_guard_passes_on_clean_data(self):
        self.assertEqual([], run(build(), [self._heavy()]))

    def test_guard_fires_on_bad_data(self):
        canon = build("Part\tKind\tWeight\nm6\tbolt\t900\n")
        self.assertEqual(1, len(run(canon, [self._heavy()])))

    def test_guard_without_a_control_is_vacuous(self):
        findings = prove(build(), [self._heavy()])
        self.assertEqual(["vacuous-guard"], [f.code for f in findings])

    def test_control_that_changes_nothing_fails(self):
        g = self._heavy()
        g.control("a control that does not inject the defect")(lambda canon: None)
        findings = prove(build(), [g])
        self.assertEqual(["control-failed"], [f.code for f in findings])
        self.assertIn("stayed green", findings[0].message)

    def test_a_real_control_proves_the_guard(self):
        g = self._heavy()
        g.control("a part over the limit")(
            lambda canon: canon.mutate("parts", "m6", Weight="900"))
        self.assertEqual([], prove(build(), [g]))

    def test_a_control_mutates_only_its_copy(self):
        canon = build()
        g = self._heavy()
        g.control("a part over the limit")(
            lambda canon: canon.mutate("parts", "m6", Weight="900"))
        prove(canon, [g])
        self.assertEqual("12", canon["parts"].by_key("m6")["Weight"].value)

    def test_a_broken_control_is_reported_not_swallowed(self):
        g = self._heavy()
        g.control("a control pointing at a row that does not exist")(
            lambda canon: canon.mutate("parts", "nope", Weight="900"))
        self.assertEqual(["control-broken"], [f.code for f in prove(build(), [g])])


class Views(unittest.TestCase):
    VIEW = View("out.md", ("parts",),
                lambda canon: "\n".join(r.key for r in canon["parts"]))

    def test_render_then_check_is_clean(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_all(build(), [self.VIEW], root)
            self.assertEqual([], check_all(build(), [self.VIEW], root))

    def test_hand_editing_a_view_is_caught(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_all(build(), [self.VIEW], root)
            target = root / "out.md"
            target.write_text(target.read_text().replace("m6", "m7"), encoding="utf-8")
            findings = check_all(build(), [self.VIEW], root)
            self.assertEqual(["view-stale"], [f.code for f in findings])

    def test_changing_the_record_makes_the_view_stale(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write_all(build(), [self.VIEW], root)
            changed = build("Part\tKind\tWeight\nm6\tbolt\t12\nm9\tnut\t3\n")
            self.assertEqual(["view-stale"],
                             [f.code for f in check_all(changed, [self.VIEW], root)])

    def test_a_missing_view_is_caught(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(["view-missing"],
                             [f.code for f in check_all(build(), [self.VIEW], Path(d))])

    def test_a_view_may_not_read_the_machine(self):
        view = View("m.md", ("parts",),
                    lambda canon: canon.measure("host.python").display())
        with self.assertRaises(ProbeInView):
            view.render(build())

    def test_a_report_may_read_the_machine(self):
        self.assertTrue(build().measure("host.python").available)

    def test_an_unavailable_measurement_is_never_a_number(self):
        reading = build().measure("no.such.probe")
        self.assertFalse(reading.available)
        self.assertIn("unavailable", reading.display())


if __name__ == "__main__":
    unittest.main()
