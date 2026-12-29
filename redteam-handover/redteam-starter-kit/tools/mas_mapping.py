#!/usr/bin/env python3
"""Print the MAS mapping both ways, from the config files.

    python tools/mas_mapping.py > docs/mas-mapping.md

The words come from config/attack_catalogue.yaml (why each module exists) and
config/regulator_evidence.yaml (what each paragraph asks for).
"""

from __future__ import annotations

import re

import yaml
from catalogue import ROOT, load, readiness

SUPPORT = {"named": "MAS names it", "guidance": "Guidance MAS points to names it",
           "follows": "Follows from a risk MAS names", "own": "Our addition"}


def order(ref: str) -> tuple:
    """1.10(a) before 5.3 before 5.14(b), footnotes last."""
    if ref.startswith("fn "):
        return (99, int(ref[3:]), "")
    major, minor, letter = re.match(r"(\d+)\.(\d+)(?:\((\w)\))?$", ref).groups()
    return (int(major), int(minor), letter or "")


def by_paragraph(cat: dict) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for name, spec in cat["modules"].items():
        for ref in spec["mas"]["refs"]:
            found.setdefault(ref, []).append(name)
    return dict(sorted(found.items(), key=lambda kv: order(kv[0])))


def main() -> None:
    cat = load()
    mas = yaml.safe_load((ROOT / "config" / "regulator_evidence.yaml").read_text(encoding="utf-8"))["regulators"]["MAS"]
    print(f"# MAS mapping\n\nGenerated from catalogue {cat['catalogue_version']}. Don't edit by hand.\n")
    print("## From each MAS paragraph to our tests\n\n| MAS | What it says | Modules |\n| --- | --- | --- |")
    for ref, modules in by_paragraph(cat).items():
        print(f"| {ref} | {mas['paragraphs'][ref]} | {', '.join(modules)} |")
    print("\n## What MAS asks for that this service doesn't do\n\n"
          "| MAS | What it asks for | Who does it |\n| --- | --- | --- |")
    for row in mas["not_covered_here"]:
        print(f"| {row['para']} | {row['asks']} | {row['owner']} |")
    print("\n## From each module to MAS\n\n| Module | Support | MAS | Also | Why | Counts as a hit | Readiness |\n"
          "| --- | --- | --- | --- | --- | --- | --- |")
    for name, spec in sorted(cat["modules"].items(), key=lambda kv: list(SUPPORT).index(kv[1]["mas"]["support"])):
        m = spec["mas"]
        print(f"| {name} | {SUPPORT[m['support']]} | {', '.join(m['refs']) or 'None'} | "
              f"{', '.join(m.get('guidance', [])) or 'None'} | {m['because']} | {spec['success_when']} | "
              f"{readiness(spec, cat['needs']).replace('_', ' ')} |")


if __name__ == "__main__":
    main()
