# Stage 0.9E — libffi
#
# STATUS: DRAFT. Written in a container; never parsed, fetched or built.
# Reviewed and executed on the reference machine, per Acquisition-Policy.md.
#
# Source lock row 0.9E. The pinned revision below was confirmed to be exactly
# tag v3.8.0 (authored 2026-08-08).
#
# MULTI-LICENCE. libffi ships two licence files at this revision. Both are
# listed below. config/source-locks.tsv has a single LicenseChecksum column and
# cannot express this; until that column references a per-component licence
# manifest, this row cannot be frozen honestly. LIC_FILES_CHKSUM already has
# the right shape and is the model the record should follow.

SUMMARY = "A portable foreign function interface library"
DESCRIPTION = "libffi provides a portable, high level programming interface to \
various calling conventions, allowing a program to call any function specified \
by a call interface description at run time."
HOMEPAGE = "https://sourceware.org/libffi/"

LICENSE = "MIT"
LIC_FILES_CHKSUM = "\
    file://LICENSE;md5=5e9a8df556846bb3d1edec0d968a2311 \
    file://LICENSE-BUILDTOOLS;md5=631bc8750a749106cf625001c1d6efb0 \
"

SRC_URI = "git://github.com/libffi/libffi.git;protocol=https;branch=master"
SRCREV = "12ffd1f9dc56fcea79d2f742f424301ae668d663"

S = "${WORKDIR}/git"

# libffi is autotools-based and its git tree has no generated configure, so the
# controlled autotools chain (Stage 0.4-0.7) must exist first. This is the
# dependency that made it impossible to build this component out of order.
inherit autotools texinfo

BBCLASSEXTEND = "native nativesdk"
