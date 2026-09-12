# Stage 0 Recipe Classification

**NON-AUTHORITATIVE — research input for a decision, not build evidence.**

Produced in a container by reading the pinned Poky tree. Confirm on the
reference machine before acting on it:

```bash
cd ~/ai-platform && source poky/oe-init-build-env build
bitbake-layers show-recipes | tee ~/ai-platform/evidence/show-recipes.txt
```

The Poky commit becomes authoritative when it is acquired through the accepted
path on the accepted host. This file does not make it so, and a research copy
never becomes authoritative because its contents happen to match.

## Baseline

| | |
|---|---|
| Canonical source | `https://git.yoctoproject.org/poky` |
| Pinned revision | `bb98354685781296e3b3737e7762412100f359c2` |
| Release | Yocto 5.0.19, Scarthgap LTS |
| Layer series | `scarthgap` |

**Pin confirmed.** `bb983546` is the commit that tag `yocto-5.0.19`
dereferences to. Checked against the tag list, not assumed.

Worth recording: the `scarthgap` *branch* head is `77d1feb3`, which is ahead of
the tag. Pinning the tag commit rather than the branch is the correct choice and
is what the record now holds.

Research fetch used the GitHub mirror, because the egress policy here denies
`git.yoctoproject.org`. That is acceptable for *reading* a known commit —
git is content-addressed, so the same commit id is the same tree by
construction, not by resemblance. It is **not** acceptable for acquisition. The
reference machine fetches from the canonical URL above.

## Classification

All twenty-one Stage 0 rows resolve against the baseline. **Category 3 is
empty: there is nothing Poky does not provide.**

### 1. PROVIDED BY PINNED POKY/OE-CORE — use the baseline recipe

No SyMoNeuRaL recipe. The recorded version and the baseline version agree.

| Stage | Component | Version | Baseline recipe |
|---|---|---|---|
| 0.3 | GNU Make | 4.4.1 | `recipes-devtools/make/make_4.4.1.bb` |
| 0.4 | GNU M4 | 1.4.19 | `recipes-devtools/m4/m4_1.4.19.bb` |
| 0.8 | pkgconf | 2.1.1 | `recipes-devtools/pkgconf/pkgconf_2.1.1.bb` |
| 0.9C | bzip2 | 1.0.8 | `recipes-extended/bzip2/bzip2_1.0.8.bb` |
| 0.9F | SQLite | 3.45.3 | `recipes-support/sqlite/sqlite3_3.45.3.bb` |
| 0.9I | Expat | 2.6.4 | `recipes-core/expat/expat_2.6.4.bb` |
| 0.9J | zstd | 1.5.5 | `recipes-extended/zstd/zstd_1.5.5.bb` |
| 0.11 | Meson | 1.3.1 | `recipes-devtools/meson/meson_1.3.1.bb` |

All four of today's release decisions — pkgconf 2.1.1, SQLite 3.45.3, Expat
2.6.4, Meson 1.3.1 — land exactly on the baseline. The stated zstd 1.5.5 is
confirmed correct and the drop decision needs no recipe.

Meson stays `Blocked` behind controlled CPython. Choosing its version does not
unblock it.

### 2. SYMONEURAL OVERRIDE REQUIRED — justification outstanding

These differ from the baseline **only because the recorded version is newer**.
That is not, by itself, a deliberate requirement. Under the acquisition policy
an override exists where we deliberately require a different source, revision,
configuration, patch set or policy — and these version numbers were selected
before Poky was pinned, so they are aspirational until someone says otherwise.

| Stage | Component | Record wants | Baseline provides | Delta |
|---|---|---|---|---|
| 0.1 | CMake | 4.4.3 | 3.28.3 | major |
| 0.2 | Ninja | 1.13.2 | 1.11.1 | minor |
| 0.5 | GNU Autoconf | 2.73 | 2.72e | patch |
| 0.6 | GNU Automake | 1.17 | 1.16.5 | minor |
| 0.7 | GNU Libtool | 2.5.4 | 2.4.7 | minor |
| 0.9A | OpenSSL | 3.5.8 | 3.5.7 | patch |
| 0.9B | zlib | 1.3.2 | 1.3.1 | patch |
| 0.9D | XZ/liblzma | 5.8.3 | 5.4.7 | minor |
| 0.9E | libffi | 3.8.0 | 3.4.6 | minor |
| 0.9G | ncurses | 6.6 | 6.4 | minor |
| 0.9H | libedit | 3.1-20260512 | 20230828-3.1 | date |

Each row needs one of two answers:

- **accept the baseline** — the record's version drops to the baseline version,
  the row becomes Category 1, and no recipe is written; or
- **override, with a stated reason** — a required feature, fix, licence change
  or policy that the baseline version does not satisfy. The reason goes in the
  record, not in the recipe comment.

Eleven overrides is a large custom layer to carry across an LTS. Each one is a
component that no longer receives Scarthgap's maintenance.

### 3. NOT PROVIDED — create a SyMoNeuRaL recipe

Empty.

### Outside the classification

| Stage | Component | |
|---|---|---|
| 0.0 | Host compiler/linker/libc | Not a recipe. The ADR-006 host boundary, a property of the reference machine. |
| 0.10 | CPython | Record says TBD. Baseline provides `python3_3.12.13`. **Decision needed.** It gates Meson (0.11) and is the Stage 0 sub-gate. |

## Correction to the existing layer

The two recipes already in `meta-symoneural` are both Category 2, and neither
carries a justification:

| Recipe | Baseline already provides | Status |
|---|---|---|
| `ninja_1.13.2.bb` | `ninja_1.11.1.bb` | duplicate unless the version delta is deliberate |
| `libffi_3.8.0.bb` | `libffi_3.4.6.bb` | duplicate unless the version delta is deliberate |

These were written before the baseline was pinned, and they are exactly the
duplication the no-duplicate-recipes rule exists to prevent. They are marked
`WITHHELD` in the layer and are not to be parsed or built until their rows in
the table above are answered. If the answer is "accept the baseline", both files
are deleted rather than kept.

## Recommended order

1. Answer CPython (0.10).
2. Answer the eleven Category 2 rows — accept baseline, or state the reason.
3. Delete the withheld recipes for every row that accepts the baseline.
4. Write recipes only for rows that keep an override, each carrying its reason.

Expanding the layer before step 2 would produce up to nineteen recipes, most of
which duplicate maintained OE-Core recipes for no recorded reason.
