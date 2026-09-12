"""Tests for the SyMoNeuRaL canon itself.

These assert two different things and keep them apart on purpose:

*   The canon is **sound** — it parses, references resolve, every guard has been
    proven able to fail, and every generated document matches its record.  This
    must always be green; it is a property of the work, not of the machine.
*   The canon's guards report **findings** about the system being described.
    Those may legitimately be red.  The test ratchets them: no new *kind* of
    violation may appear without someone deciding it is acceptable.
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from symon_canon import Refused, agree, load_instance     # noqa: E402
from symon_canon.guard import prove, run                  # noqa: E402
from symon_canon.render import check_all                  # noqa: E402

INSTANCE = load_instance(ROOT / "canon")

sys.path.insert(0, str(ROOT / "canon"))
from readers import (                                     # noqa: E402
    Applications, CurrentRuntimes, Decisions, Sources, SourceLocks, State,
    classify_license,
)

#: Violations the operator has seen and accepted as the true current state.
#: A new guard id appearing here is a new fact about the machine, and has to be
#: looked at rather than absorbed.
ACCEPTED = {"backup-untested"}


class Soundness(unittest.TestCase):
    def setUp(self):
        self.canon = INSTANCE.load()

    def test_every_record_parses_and_references_resolve(self):
        findings = self.canon.validate()
        self.assertEqual([], findings, "\n".join(str(f) for f in findings))

    def test_every_guard_can_be_watched_go_red(self):
        findings = prove(self.canon, INSTANCE.guards)
        self.assertEqual([], findings, "\n".join(str(f) for f in findings))

    def test_every_guard_declares_a_control(self):
        for g in INSTANCE.guards:
            self.assertTrue(g.controls, f"{g.id} declares no negative control")

    def test_every_view_matches_its_record(self):
        findings = check_all(self.canon, INSTANCE.views, INSTANCE.root)
        self.assertEqual([], findings, "\n".join(str(f) for f in findings))

    def test_no_view_reads_the_machine(self):
        for view in INSTANCE.views:
            view.render(self.canon)          # raises ProbeInView if one does

    def test_no_unexpected_violation_kind(self):
        seen = {v.guard for v in run(self.canon, INSTANCE.guards)}
        self.assertEqual(set(), seen - ACCEPTED,
                         "a new kind of violation appeared and needs a decision")


class Readers(unittest.TestCase):
    def setUp(self):
        self.canon = INSTANCE.load()

    def test_an_open_architecture_decision_is_refused_not_guessed(self):
        current = CurrentRuntimes(self.canon)
        with self.assertRaises(Refused) as caught:
            current.successor("symoneural-diffuse")
        self.assertIn("open architecture decision", str(caught.exception))

    def test_a_settled_successor_is_returned(self):
        self.assertEqual(
            "symoneural-crypto",
            CurrentRuntimes(self.canon).successor("symoneural-miner"),
        )

    def test_recoverability_is_refused_when_half_recorded(self):
        with self.assertRaises(Refused):
            State(self.canon).recoverable("application-state")

    def test_recoverability_is_false_when_the_restore_is_untested(self):
        self.assertFalse(State(self.canon).recoverable("models-original"))

    def test_readiness_is_only_what_the_record_states(self):
        apps = Applications(self.canon)
        stated = len(apps.ready()) + len(apps.unstated())
        self.assertLessEqual(stated, len(apps))
        self.assertTrue(apps.unstated(),
                        "surfaces with no recorded state should be counted as "
                        "unmeasured, not folded into ready")

    def test_nothing_is_accepted_until_it_is_pinned(self):
        sources = Sources(self.canon)
        self.assertEqual([], sources.accepted())
        self.assertIn("exact source revision pinned",
                      sources.gaps("ggml-org/llama.cpp"))

    def test_a_source_with_no_licence_yields_no_derived_class(self):
        with self.assertRaises(Refused):
            Sources(self.canon).derived_class("unidentified/zeus")

    def test_a_pending_digest_is_refused_not_softened(self):
        with self.assertRaises(Refused):
            SourceLocks(self.canon).digest("CPython")

    def test_every_open_question_has_a_next_step(self):
        self.assertEqual([], Decisions(self.canon).unactionable())

    def test_the_four_first_questions_are_marked(self):
        self.assertEqual(
            ["A12", "B1", "B2", "B13"],
            sorted((r.key for r in Decisions(self.canon).first()),
                   key=lambda k: (k[0], int(k[1:]))),
        )


class LicenceDerivation(unittest.TestCase):
    def test_single_identifiers(self):
        self.assertEqual("permissive", classify_license("MIT"))
        self.assertEqual("weak-copyleft", classify_license("LGPL-2.1-or-later"))
        self.assertEqual("strong-copyleft", classify_license("GPL-3.0-only"))
        self.assertEqual("network-copyleft", classify_license("AGPL-3.0-only"))
        self.assertEqual("proprietary", classify_license("LicenseRef-NVIDIA-EULA"))

    def test_or_lets_us_choose_the_least_restrictive(self):
        self.assertEqual("permissive", classify_license("MIT OR Apache-2.0"))
        self.assertEqual("permissive", classify_license("MIT OR GPL-2.0-only"))

    def test_and_across_classes_is_mixed_not_rounded(self):
        self.assertEqual("mixed", classify_license("Apache-2.0 AND AGPL-3.0-only"))
        self.assertEqual("mixed", classify_license("MIT AND GPL-2.0-only"))

    def test_an_unrecognised_identifier_is_unverified_not_permissive(self):
        self.assertEqual("unverified", classify_license("SomeCompany-Internal-1.0"))
        self.assertEqual("unverified", classify_license(""))

    def test_the_two_corrections_that_were_made_by_hand(self):
        # Both of these were once written down wrong, and both are now derived.
        sources = Sources(self.canon_or_load())
        self.assertEqual("network-copyleft", sources.derived_class("ViewComfy/ViewComfy"))
        self.assertEqual("strong-copyleft",
                         sources.derived_class("comfyanonymous/ComfyUI"))

    @staticmethod
    def canon_or_load():
        return INSTANCE.load()


class Suite(unittest.TestCase):
    def test_agree_reports_every_section(self):
        report = agree(INSTANCE)
        text = report.text()
        for section in ("== records ==", "== guards ==",
                        "== negative controls ==", "== views =="):
            self.assertIn(section, text)


if __name__ == "__main__":
    unittest.main()
