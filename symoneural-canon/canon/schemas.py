"""The shape of the SyMoNeuRaL records.

Seven records.  Each one holds a class of fact exactly once, and everything
else in the package — the Markdown, the guards, the reports — is a reading of
these files.

Provenance of the rows is recorded on each schema, because "where did this
table come from" is the first question anyone asks of a record they did not
write.
"""

from symon_canon import Column, Schema

# -- vocabularies --------------------------------------------------------

STATUS = (
    "Architecture Defined", "Source Candidate", "Source Selected",
    "Verification Pending", "Built", "Tested", "Integration Verified",
    "Frozen", "Restricted", "Deferred",
)

#: How a source's license constrains us.  Classification is *derived from the
#: license text* and cross-checked by a guard; recording it by hand is how
#: "ComfyUI is LGPLv3" and "ViewComfy is MIT" both got written down once.
CLASSIFICATION = (
    "permissive", "weak-copyleft", "strong-copyleft", "network-copyleft",
    "proprietary", "mixed", "unverified",
)

#: What we have decided to do about it.
POSTURE = ("approved", "candidate", "conditional", "restricted", "pending", "rejected")

#: How the source is integrated.  This, not the license alone, decides whether
#: an obligation reaches SyMoNeuRaL-owned code.
BOUNDARY = (
    "proprietary-core",      # compiled/linked into owned code, shipped together
    "linked-boundary",       # dynamically linked across a deliberate boundary
    "separate-process",      # own process/container, arms-length interface
    "build-time-only",       # used to build; not shipped
    "external-service",      # not distributed by us at all
)

LOCK_STATUS = ("Host boundary", "Selected", "Candidate", "Optional", "Blocked", "Frozen")

YESNO = ("YES", "NO")

DECISION_CLASS = ("owner-only", "unmeasured", "outside-engineering", "parked")

APP_STATUS = ("ready", "hand-started", "disabled", "config-gated-off", "not-built")

CURRENT_STATUS = ("ready", "hand-started", "disabled", "config-gated-off", "unknown")

RUNTIME_NAME = r"^symoneural-[a-z][a-z-]*$"


# -- 1. the rebuild runtime namespaces -----------------------------------

RUNTIMES = Schema(
    name="runtimes",
    key="Runtime",
    doc="The named SyMoNeuRaL runtime namespaces of the first-principles rebuild.",
    source="Runtime-Registry.md (v6) and the SyMoNSaysLLC runtime-direction notes.",
    readers=("readers.Runtimes",),
    columns=(
        Column("Runtime", key=True, required=True, unique=True, kind="ident",
               pattern=RUNTIME_NAME),
        Column("Stage", declare=True, doc="Build stage that owns this runtime."),
        Column("Status", declare=True, enum=STATUS,
               doc="Architecture/evidence status. Not 'built' because it was discussed."),
        Column("Purpose", required=True),
        Column("Direction", declare=True, doc="Primary dependency direction."),
        Column("HoldPoint", declare=True,
               doc="What must pass before this runtime may proceed."),
        Column("BusinessJustification", declare=True,
               doc="Why SyMoNSays LLC builds this. Owner-written."),
        Column("ScopeBoundaries", declare=True,
               doc="What this runtime deliberately does not do."),
        Column("Aliases"),
        Column("DeployMethod", declare=True),
        Column("Owner", declare=True),
        Column("Notes"),
    ),
)


# -- 2. the machine that is running today --------------------------------

CURRENT_RUNTIMES = Schema(
    name="current-runtimes",
    key="Runtime",
    doc=(
        "Runtimes on the box as it runs today. Separate from `runtimes` on "
        "purpose: ADR-001 says the current system is a reference, not the new "
        "build, and two records keep that structural instead of rhetorical."
    ),
    source="The runtime column of the Rough Graph in SyMoNSaysLLC.md.",
    readers=("readers.CurrentRuntimes",),
    columns=(
        Column("Runtime", key=True, required=True, unique=True, kind="ident",
               pattern=RUNTIME_NAME),
        Column("Status", declare=True, enum=CURRENT_STATUS),
        Column("Successor", declare=True, ref="runtimes.Runtime",
               doc="Which rebuild namespace inherits this. PENDING is an open decision."),
        Column("VramResident", measured=True, probe="gpu.vram_used",
               doc="Never stored. Read from the card at report time."),
        Column("Notes"),
    ),
)


# -- 3. what a visitor actually uses -------------------------------------

APPLICATIONS = Schema(
    name="applications",
    key="Application",
    doc="Surfaces offered to a user, and the runtime each one sits on.",
    source="The Rough Graph in SyMoNSaysLLC.md.",
    readers=("readers.Applications",),
    columns=(
        Column("Application", key=True, required=True, unique=True, kind="ident"),
        Column("Runtime", required=True, ref="current-runtimes.Runtime"),
        Column("Parent", ref="applications.Application",
               doc="The surface this one lives inside. Blank means top level — "
                   "a legitimate absence, distinct from PENDING, which means "
                   "the source record named a parent nobody can identify."),
        Column("Status", declare=True, enum=APP_STATUS),
        Column("Notes"),
    ),
)


# -- 4. the source/licence ledger ----------------------------------------

SOURCES = Schema(
    name="sources",
    key="Source",
    doc=(
        "Every upstream considered for SyMoNeuRaL, its licence, how it would "
        "be integrated, and whether it has actually been accepted."
    ),
    source="The three licence tables and the runtime-source direction section of SyMoNSaysLLC.md.",
    readers=("readers.Sources",),
    columns=(
        Column("Source", key=True, required=True, unique=True, kind="ident",
               doc="Canonical upstream identity, owner/repo where one exists."),
        Column("Upstream", declare=True, doc="Where the source actually comes from."),
        Column("License", declare=True,
               doc="SPDX expression as recorded. A guard derives Classification from it."),
        Column("Classification", required=True, enum=CLASSIFICATION),
        Column("Posture", required=True, enum=POSTURE),
        Column("Runtimes", declare=True, multi=",", ref="runtimes.Runtime",
               doc="Which rebuild runtimes consume it. PENDING where undecided."),
        Column("Boundary", declare=True, enum=BOUNDARY,
               doc="How it is integrated. This is what decides obligation reach."),
        Column("Revision", declare=True,
               doc="SRCREV. Nothing is accepted until this is pinned."),
        Column("LicenseChecksum", declare=True),
        Column("VerifiedOn", declare=True, kind="date"),
        Column("Recommendation"),
        Column("Notes"),
    ),
)


# -- 5. the Stage 0 toolchain locks --------------------------------------

SOURCE_LOCKS = Schema(
    name="source-locks",
    key="Component",
    doc="Stage 0 controlled-toolchain components and their freeze state.",
    source="config/source-locks.tsv from documentation package v6.",
    readers=("readers.SourceLocks",),
    columns=(
        Column("Component", key=True, required=True, unique=True),
        Column("Stage", required=True),
        Column("Version", declare=True),
        Column("Status", required=True, enum=LOCK_STATUS),
        Column("CanonicalSource", declare=True),
        Column("CommitOrTag", declare=True),
        Column("SHA256", declare=True, kind="sha256"),
        Column("License", declare=True),
        Column("LicenseChecksum", declare=True),
        Column("VerifiedByMethod", declare=True),
        Column("VerifiedOn", declare=True, kind="date"),
        Column("Notes"),
    ),
)


# -- 6. where state lives ------------------------------------------------

STATE = Schema(
    name="state",
    key="Class",
    doc="Classes of persistent state, and whether each is actually recoverable.",
    source="config/state-inventory.tsv from documentation package v6.",
    readers=("readers.State",),
    columns=(
        Column("Class", key=True, required=True, unique=True, kind="ident"),
        Column("PathOrStore", declare=True),
        Column("Authoritative", declare=True, enum=YESNO),
        Column("BackedUp", declare=True, enum=YESNO),
        Column("RestoreTested", declare=True, enum=YESNO,
               doc="A backup nobody has restored from is not a backup."),
        Column("Sensitive", declare=True, enum=YESNO),
        Column("Owner", declare=True),
        Column("Notes", doc="Never record a secret value here. A guard enforces it."),
    ),
)


# -- 7. the open decisions -----------------------------------------------

DECISIONS = Schema(
    name="decisions",
    key="Id",
    doc=(
        "Questions that are open, who they belong to, and what would close "
        "them. A decision list that lives in prose goes stale silently; this "
        "one is rendered from the record and cannot."
    ),
    source="Sections A, B and C of the open-questions pass in SyMoNSaysLLC.md.",
    readers=("readers.Decisions",),
    columns=(
        Column("Id", key=True, required=True, unique=True, kind="ident"),
        Column("Class", required=True, enum=DECISION_CLASS),
        Column("Question", required=True),
        Column("Why", declare=True, doc="Why it is stuck, or why it matters."),
        Column("NextStep", declare=True,
               doc="The action that would close it. An open question with no "
                   "next step is not a decision, it is a worry."),
        Column("Owner", declare=True),
        Column("Priority", declare=True, enum=("first", "normal")),
        Column("Answer", declare=True),
        Column("AnsweredOn", kind="date",
               doc="Blank while the question is open. A guard requires it once "
                   "an answer exists."),
    ),
)


SCHEMAS = [
    RUNTIMES, CURRENT_RUNTIMES, APPLICATIONS, SOURCES,
    SOURCE_LOCKS, STATE, DECISIONS,
]
