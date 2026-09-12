"""The several readers.

Each one answers a question someone actually asks, and refuses when the record
does not answer it.  The refusals are the point: "which runtime owns image
generation" has no answer today, and a reader that returned a plausible one
would bury an open architecture decision under a confident string.
"""

from __future__ import annotations

from symon_canon import Reader, Refused
from symon_canon.record import Row

# -- licence derivation ---------------------------------------------------

#: Class of a single SPDX identifier.  Anything not listed is unverified, not
#: assumed permissive.
_CLASS_OF = {
    "permissive": (
        "MIT", "BSD-2-Clause", "BSD-3-Clause", "Apache-2.0", "ISC", "Zlib",
        "PSF-2.0", "0BSD", "Unlicense", "NCSA", "curl", "bzip2-1.0.6",
        "X11", "MIT-0", "BSL-1.0", "Python-2.0",
    ),
    "weak-copyleft": (
        "LGPL-2.0-only", "LGPL-2.0-or-later", "LGPL-2.1-only",
        "LGPL-2.1-or-later", "LGPL-3.0-only", "LGPL-3.0-or-later",
        "MPL-2.0", "EPL-2.0", "CDDL-1.0",
    ),
    "strong-copyleft": (
        "GPL-2.0-only", "GPL-2.0-or-later", "GPL-3.0-only", "GPL-3.0-or-later",
    ),
    "network-copyleft": (
        "AGPL-3.0-only", "AGPL-3.0-or-later", "SSPL-1.0",
    ),
    "proprietary": (
        "LicenseRef-NVIDIA-EULA", "LicenseRef-Proprietary-AllRightsReserved",
    ),
}

_TOKEN_CLASS = {tok: cls for cls, toks in _CLASS_OF.items() for tok in toks}

#: Restrictiveness order, used only to resolve an OR choice.
_RANK = ["permissive", "weak-copyleft", "strong-copyleft", "network-copyleft",
         "proprietary"]


def class_of_token(token: str) -> str:
    token = token.strip().strip("()")
    if token.startswith("LicenseRef-"):
        return _TOKEN_CLASS.get(token, "proprietary")
    return _TOKEN_CLASS.get(token, "unverified")


def classify_license(expression: str) -> str:
    """Derive a classification from an SPDX-ish expression.

    OR means we may choose, so the effective class is the least restrictive
    available.  AND means several licences apply to different parts, so a span
    of classes is `mixed` — which is the finding, not a rounding error.
    """
    text = expression.strip()
    if not text:
        return "unverified"
    if " OR " in text:
        options = [class_of_token(p) for p in text.split(" OR ")]
        if "unverified" in options:
            return "unverified"
        return min(options, key=_RANK.index)
    parts = [class_of_token(p) for p in text.split(" AND ")]
    if "unverified" in parts:
        return "unverified"
    unique = set(parts)
    if len(unique) > 1:
        return "mixed"
    return parts[0]


#: Boundaries at which an obligation reaches SyMoNeuRaL-owned code.
REACHES_OWNED_CODE = ("proprietary-core",)


# -- readers --------------------------------------------------------------

class Runtimes(Reader):
    record_name = "runtimes"

    def hold_point(self, runtime: str) -> str:
        """What must pass before this runtime proceeds.

        Refuses when unrecorded.  A runtime with no hold point is not a
        runtime that may proceed freely; it is one nobody has gated.
        """
        return self.must(runtime, "HoldPoint")

    def deferred(self) -> list[Row]:
        return self.record.where(Status="Deferred")

    def stages(self) -> dict[str, list[Row]]:
        return self.group("Stage")

    def unjustified(self) -> list[Row]:
        """Runtimes with no business justification on record."""
        return self.unknown("BusinessJustification")


class CurrentRuntimes(Reader):
    record_name = "current-runtimes"

    def successor(self, runtime: str) -> str:
        cell = self.cell(runtime, "Successor")
        if cell.pending:
            raise self.refuse(
                f"{runtime} has no declared rebuild namespace. This is an open "
                f"architecture decision, not a lookup failure"
            )
        return cell.value

    def homeless(self) -> list[Row]:
        """Running runtimes with nowhere to land in the rebuild."""
        return self.unknown("Successor")

    def inherited_by(self, rebuild_runtime: str) -> list[Row]:
        return self.record.where(Successor=rebuild_runtime)


class Applications(Reader):
    record_name = "applications"

    def runtime_of(self, application: str) -> str:
        return self.must(application, "Runtime")

    def on_runtime(self, runtime: str) -> list[Row]:
        return self.record.where(Runtime=runtime)

    def children_of(self, application: str) -> list[Row]:
        return self.record.where(Parent=application)

    def roots(self) -> list[Row]:
        return [r for r in self.record if r["Parent"].absent]

    def ready(self) -> list[Row]:
        """Only surfaces the record says are ready.

        Absence of a status is not readiness.  Ten of twelve being ready is a
        claim the record has to make row by row.
        """
        return self.record.where(Status="ready")

    def unstated(self) -> list[Row]:
        return self.unknown("Status")


class Sources(Reader):
    record_name = "sources"

    #: The recordable half of the ten-step source acceptance rule.  The other
    #: half (recipe created, source fetched, build and runtime deps identified)
    #: lives in the build system, not here.
    ACCEPTANCE = (
        ("Upstream", "canonical upstream confirmed"),
        ("License", "exact licence confirmed"),
        ("Boundary", "allowed integration posture confirmed"),
        ("Revision", "exact source revision pinned"),
        ("LicenseChecksum", "licence checksum recorded"),
        ("VerifiedOn", "verification dated"),
    )

    def gaps(self, source: str) -> list[str]:
        """What still stands between this source and acceptance."""
        row = self.row(source)
        return [why for col, why in self.ACCEPTANCE if not row[col].known]

    def accepted(self) -> list[Row]:
        return self.record.where(Posture="approved")

    def for_runtime(self, runtime: str) -> list[Row]:
        return [r for r in self.record if runtime in r["Runtimes"].as_list(",")]

    def by_classification(self) -> dict[str, list[Row]]:
        return self.group("Classification")

    def reaching_owned_code(self) -> list[Row]:
        return [r for r in self.record if r["Boundary"].in_(REACHES_OWNED_CODE)]

    def copyleft(self) -> list[Row]:
        return [r for r in self.record
                if r["Classification"].in_(("strong-copyleft", "network-copyleft"))]

    def unverified(self) -> list[Row]:
        return self.record.where(Classification="unverified")

    def declared_class(self, source: str) -> str:
        return self.must(source, "Classification")

    def derived_class(self, source: str) -> str:
        """Classification implied by the licence text.

        Refuses when the licence itself is unrecorded — deriving a class from
        a blank is exactly the guess this framework exists to prevent.
        """
        cell = self.cell(source, "License")
        if not cell.known:
            raise self.refuse(
                f"{source} has no recorded licence, so no classification can "
                f"be derived from one"
            )
        return classify_license(cell.value)


class SourceLocks(Reader):
    record_name = "source-locks"

    def frozen(self) -> list[Row]:
        return self.record.where(Status="Frozen")

    def blocked(self) -> list[Row]:
        return self.record.where(Status="Blocked")

    def undigested(self) -> list[Row]:
        return self.unknown("SHA256")

    def digest(self, component: str) -> str:
        """Refuses on PENDING. A pending digest is not a weak digest."""
        return self.must(component, "SHA256")


class State(Reader):
    record_name = "state"

    def recoverable(self, cls: str) -> bool:
        """True only when backed up *and* a restore has been tested.

        Refuses when either is unrecorded.  This is the reader form of a rule
        the project wrote down and then could not enforce: a backup nobody has
        restored from is not a backup.
        """
        row = self.row(cls)
        backed, tested = row["BackedUp"], row["RestoreTested"]
        if not backed.known or not tested.known:
            raise self.refuse(
                f"{cls}: recoverability is unknown "
                f"(BackedUp={backed.display()}, RestoreTested={tested.display()})"
            )
        return backed.value == "YES" and tested.value == "YES"

    def untested_backups(self) -> list[Row]:
        return [r for r in self.record
                if r["BackedUp"].is_("YES") and r["RestoreTested"].is_("NO")]

    def sensitive(self) -> list[Row]:
        return self.record.where(Sensitive="YES")


class Decisions(Reader):
    record_name = "decisions"

    def open(self) -> list[Row]:
        return [r for r in self.record if not r["Answer"].known]

    def answered(self) -> list[Row]:
        return [r for r in self.record if r["Answer"].known]

    def first(self) -> list[Row]:
        return [r for r in self.open() if r["Priority"].is_("first")]

    def by_class(self) -> dict[str, list[Row]]:
        return self.group("Class")

    def unactionable(self) -> list[Row]:
        """Open questions with no recorded way to close them."""
        return [r for r in self.open() if not r["NextStep"].known]


ALL = (Runtimes, CurrentRuntimes, Applications, Sources, SourceLocks, State, Decisions)
