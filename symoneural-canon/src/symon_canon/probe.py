"""Measurements.

Rule: measurements are not stored.  A probe reads the machine at report time,
so a stale figure is impossible by construction.

The corollary matters as much as the rule: a probe that cannot run reports that
it could not run.  It never falls back to a remembered number, and nothing
downstream is allowed to turn "unavailable" into a figure.  A projected number
printed in the voice of a measurement is the one mistake this project has
already made once and written down.
"""

from __future__ import annotations

import platform
import shutil
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Callable


@dataclass(frozen=True)
class Measurement:
    name: str
    value: str
    unit: str
    how: str                          # exactly how it was read
    at: str

    @property
    def available(self) -> bool:
        return True

    def display(self) -> str:
        return f"{self.value}{(' ' + self.unit) if self.unit else ''}"


@dataclass(frozen=True)
class Unavailable:
    name: str
    reason: str
    how: str
    at: str

    @property
    def available(self) -> bool:
        return False

    def display(self) -> str:
        return f"unavailable — {self.reason}"


Reading = Measurement | Unavailable


class ProbeRegistry:
    def __init__(self) -> None:
        self._probes: dict[str, tuple[Callable[[], tuple[str, str]], str, str]] = {}

    def register(self, name: str, how: str, unit: str = "") -> Callable:
        def deco(fn: Callable[[], str]) -> Callable[[], str]:
            self._probes[name] = (fn, how, unit)
            return fn
        return deco

    def names(self) -> list[str]:
        return sorted(self._probes)

    def read(self, name: str) -> Reading:
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        if name not in self._probes:
            return Unavailable(name, f"no probe named {name!r}", "—", now)
        fn, how, unit = self._probes[name]
        try:
            value = fn()
        except Exception as exc:                      # noqa: BLE001 - honest report
            return Unavailable(name, f"{type(exc).__name__}: {exc}", how, now)
        if value is None or str(value).strip() == "":
            return Unavailable(name, "probe returned nothing", how, now)
        return Measurement(name, str(value).strip(), unit, how, now)

    def read_all(self) -> dict[str, Reading]:
        return {n: self.read(n) for n in self.names()}


PROBES = ProbeRegistry()


def _run(*argv: str) -> str:
    exe = shutil.which(argv[0])
    if not exe:
        raise FileNotFoundError(f"{argv[0]} is not on PATH")
    out = subprocess.run(
        [exe, *argv[1:]], capture_output=True, text=True, timeout=20, check=True
    )
    return out.stdout.strip()


@PROBES.register("host.python", how="sys.version_info")
def _python() -> str:
    return ".".join(str(p) for p in sys.version_info[:3])


@PROBES.register("host.kernel", how="platform.release()")
def _kernel() -> str:
    return platform.release()


@PROBES.register("host.arch", how="platform.machine()")
def _arch() -> str:
    return platform.machine()


@PROBES.register("host.os", how="/etc/os-release PRETTY_NAME")
def _os() -> str:
    for line in open("/etc/os-release", encoding="utf-8"):
        if line.startswith("PRETTY_NAME="):
            return line.split("=", 1)[1].strip().strip('"')
    raise KeyError("PRETTY_NAME not in /etc/os-release")


@PROBES.register("gpu.name", how="nvidia-smi --query-gpu=name")
def _gpu_name() -> str:
    return _run("nvidia-smi", "--query-gpu=name", "--format=csv,noheader").splitlines()[0]


@PROBES.register("gpu.driver", how="nvidia-smi --query-gpu=driver_version")
def _gpu_driver() -> str:
    return _run(
        "nvidia-smi", "--query-gpu=driver_version", "--format=csv,noheader"
    ).splitlines()[0]


@PROBES.register("gpu.vram_total", how="nvidia-smi --query-gpu=memory.total", unit="MiB")
def _gpu_vram() -> str:
    line = _run(
        "nvidia-smi", "--query-gpu=memory.total", "--format=csv,noheader,nounits"
    ).splitlines()[0]
    return line.strip()


@PROBES.register("gpu.vram_used", how="nvidia-smi --query-gpu=memory.used", unit="MiB")
def _gpu_vram_used() -> str:
    line = _run(
        "nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"
    ).splitlines()[0]
    return line.strip()
