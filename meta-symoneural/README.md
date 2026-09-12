# meta-symoneural

The SyMoNeuRaL metadata layer. Recipes here are the only sanctioned way a
component enters the build.

This directory is the source of truth. `scripts/symo-init-workspace.sh` mirrors
it into `~/ai-platform/meta-symoneural`. Edit here; never edit the workspace
copy.

## Layout

```text
meta-symoneural/
├── conf/layer.conf
├── licences.tsv            component → licence file → md5 + sha256
├── recipes-devtools/       Stage 0 toolchain
└── recipes-symoneural/     owned runtimes, later stages
```

## Status

| Recipe | Stage | State |
|---|---|---|
| `ninja_1.13.2.bb` | 0.2 | DRAFT — never parsed, fetched or built |
| `libffi_3.8.0.bb` | 0.9E | DRAFT — never parsed, fetched or built |

Both were written in a container, which cannot run BitBake and whose results
would not count if it could. They are reviewed and executed on the reference
machine. See `../Acquisition-Policy.md`.

`conf/layer.conf` will not parse until `LAYERSERIES_COMPAT_symoneural` is set.
That is deliberate: it is decided by the Poky revision selection, and a layer
parsing against an unknown series is not pinned.

## Why two checksums

`LIC_FILES_CHKSUM` takes md5; `config/source-locks.tsv` records sha256. Both are
needed and they are not interchangeable. `licences.tsv` holds the mapping so
neither has to be re-derived by hand, and so a mismatch between the recipe and
the record is visible rather than latent.

## Adding a component

1. Identify the canonical source. A mirror is not a substitute for a recorded
   canonical source; substituting one is a source-policy decision.
2. Accept the licence and record every licence file the component ships, not
   just the first one.
3. Write the recipe with `SRC_URI`, `SRCREV` or `sha256sum`, and
   `LIC_FILES_CHKSUM`.
4. Confirm the pinned revision actually is the claimed version. A recorded
   revision that turns out to be an arbitrary commit is a silent version
   change.
5. Add the licence rows to `licences.tsv`.
6. On the reference machine: `bitbake <component> -c fetch`, then `-c unpack`,
   then `scripts/symo-verify-acquisition.sh <component>`.
7. Only then update `config/source-locks.tsv`.

Step 6 happens on the box. Nothing acquired anywhere else is promoted.
