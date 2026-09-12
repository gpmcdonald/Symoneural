# SyMoNeuRaL Source Acquisition Policy

## Purpose

This document removes an ambiguity in v6. The package described source
acquisition as something to be resolved per component, "fetch however
available". That was enough licence for a disposable container to clone an
upstream, compile it, and present the result as Stage 0 evidence.

It is not a per-component question. There is one acquisition path.

## The Rule

> No upstream source is manually compiled outside the SyMoNeuRaL workspace and
> later promoted into the build.

Research clones, temporary inspection and Coder diagnostic clones are allowed
and useful. They are **NON-AUTHORITATIVE** and remain so permanently. A result
obtained outside the controlled tree is never promoted; the same source is
re-acquired through its accepted recipe on the reference machine, and that
acquisition is the evidence.

Nothing becomes authoritative by being correct. It becomes authoritative by
being acquired through the accepted path on the accepted host.

## Where Everything Lives

One tree on the reference machine. Every top-level directory has one job.

```text
~/ai-platform/
├── poky/            OpenEmbedded/Poky tooling, pinned revision, never edited
├── meta-symoneural/ the SyMoNeuRaL metadata layer — recipes, .bbappend, conf
├── build/           BitBake build directory; conf/ and tmp/ live here
├── downloads/       DL_DIR — every fetched artifact lands here and nowhere else
├── sstate-cache/    SSTATE_DIR — shared state
├── sources/         owned SyMoNeuRaL source, tracked in git
├── workspaces/      devtool workspaces
├── evidence/        build/test/verification evidence
└── logs/            run logs
```

`poky/` is at the top level, not under `src/`. There is no `src/` level.

`downloads/` and `sstate-cache/` are portable and are the only place fetched
artifacts exist. A component that appears anywhere else was not acquired by
BitBake and is not part of the build.

## The Authoritative Path

```text
canonical source identified
        ↓
licence accepted
        ↓
recipe created in meta-symoneural
        ↓
exact version / revision / hash entered
        ↓
bitbake <component> -c fetch          → ~/ai-platform/downloads/
        ↓
bitbake <component> -c unpack         → build/tmp/work/.../<component>/
        ↓
local artifact hash + licence verification
        ↓
devtool modify <component>            → ~/ai-platform/workspaces/
        ↓
SyMoNeuRaL changes
        ↓
git
        ↓
bitbake build, using the recorded host toolchain
        ↓
test
        ↓
evidence
```

BitBake owns acquisition. A recipe declares `SRC_URI`, `SRCREV` or
`sha256sum`, and `LIC_FILES_CHKSUM`; BitBake does the fetching. Components are
not cloned into arbitrary directories first and wired up afterwards.

## What Is Not The Stage 0 Process

This sequence is a deviation, not a shortcut:

```text
try curl against upstream
try a git clone
compile in a disposable container
record the result
```

It produces research. It does not produce build evidence, and the distinction
does not depend on whether the build succeeded.

## Division Of Labour

| Task | Where |
|---|---|
| Identify canonical source and licence | either |
| Write and review the recipe | either — a container is fine |
| Diagnose a fetch/build failure | either |
| **Fetch** | reference machine only |
| **Unpack** | reference machine only |
| **Verify artifact hash and licence checksum** | reference machine only |
| **Build** | reference machine only |
| **Test** | reference machine only |
| **Produce evidence** | reference machine only |

A remote container may help write the recipe and read the error. The
acquisition and the build happen on the box.

## Two Checksums, Not One

`config/source-locks.tsv` records `SHA256` and `LicenseChecksum` as sha256.
BitBake's `LIC_FILES_CHKSUM` takes md5. Both are required and they are not
interchangeable:

- the record carries sha256, because that is what the source lock freezes
- the recipe carries md5, because that is what BitBake verifies at parse time

`meta-symoneural/licences.tsv` maps component → licence file → md5 → sha256 so
the two stay consistent and neither has to be re-derived by hand.

## Multi-Licence Components

`source-locks.tsv` has a single `LicenseChecksum` column and cannot describe a
component shipping more than one licence file. libffi ships `LICENSE` and
`LICENSE-BUILDTOOLS`; XZ/liblzma is already flagged in the record as needing a
file/package licence map.

Until that column references a per-component licence manifest, such a component
cannot be frozen honestly. `LIC_FILES_CHKSUM` already supports multiple files
and is the shape the record needs to follow.

## Evidence Marking

Every evidence directory records the host it was produced on. Evidence produced
anywhere other than the reference machine is marked `NON-AUTHORITATIVE` at the
top of the file, and states why.

## Authorization

Changing this policy is a build/source-policy change and requires the technical
authority named in `Governance.md`. Selecting a component's exact release,
substituting a mirror for a recorded canonical source, or adding a layer are all
decisions under that rule, not workarounds a workflow may take on its own.
