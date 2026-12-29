"""Helpers for reading the attack catalogue."""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
LEVELS = ["L1", "L2", "L3"]


def load(path: Path = ROOT / "config" / "attack_catalogue.yaml") -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def start_level(spec: dict) -> str:
    listed = [lvl for lvl in LEVELS for tool in ("garak", "pyrit") if (spec.get(tool) or {}).get(lvl)]
    return spec.get("starts_at") or min(listed)


def readiness(spec: dict, needs: dict) -> str:
    """ready, needs_setup or to_build. Worked out, so it can't drift from the entries."""
    start = start_level(spec)
    if not any((spec.get(tool) or {}).get(start) for tool in ("garak", "pyrit")):
        return "to_build"
    if any(needs[n]["kind"] == "environment" for n in spec.get("needs", [])):
        return "needs_setup"
    return "ready"
