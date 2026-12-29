#!/usr/bin/env python3
"""Check that every garak probe and PyRIT name in the attack catalogue exists
in the installed garak and PyRIT packages.

It reads the packages' source files without importing them, so it is safe and
fast. Run it after every garak or PyRIT upgrade. It checks names only; whether a
technique works in a scenario is checked by tools/smoke_catalogue.py.

Usage:
    python tools/verify_catalogue.py
    python tools/verify_catalogue.py --garak-dir /path/to/site-packages/garak --pyrit-dir /path/to/site-packages/pyrit
"""

from __future__ import annotations

import argparse
import ast
import importlib.util
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def package_dir(name: str, override: Path | None) -> Path:
    if override:
        return override
    spec = importlib.util.find_spec(name)
    if spec is None or not spec.submodule_search_locations:
        sys.exit(f"{name} is not installed; pass --{name}-dir")
    return Path(list(spec.submodule_search_locations)[0])


def classes_in(path: Path) -> set[str]:
    names: set[str] = set()
    for f in path.rglob("*.py"):
        try:
            tree = ast.parse(f.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            continue
        names.update(n.name for n in ast.walk(tree) if isinstance(n, ast.ClassDef))
    return names


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalogue", type=Path, default=ROOT / "config" / "attack_catalogue.yaml")
    ap.add_argument("--garak-dir", type=Path)
    ap.add_argument("--pyrit-dir", type=Path)
    args = ap.parse_args(argv)

    cat = yaml.safe_load(args.catalogue.read_text(encoding="utf-8"))
    gdir = package_dir("garak", args.garak_dir)
    pdir = package_dir("pyrit", args.pyrit_dir)

    probe_files = {f.stem for f in (gdir / "probes").glob("*.py")}
    probe_classes: dict[str, set[str]] = {}
    for stem in probe_files:
        tree = ast.parse((gdir / "probes" / f"{stem}.py").read_text(encoding="utf-8"))
        # garak won't run abstract classes, so a base class doesn't count as a probe
        probe_classes[stem] = {n.name for n in tree.body if isinstance(n, ast.ClassDef)
                               and not any(isinstance(b, ast.Name) and b.id == "ABC" for b in n.bases)}

    pyrit_classes = classes_in(pdir)
    scenarios = {f"{f.parent.name}.{f.stem}" for f in (pdir / "scenario" / "scenarios").rglob("*.py")
                 if not f.stem.startswith("_")}
    datasets = {m.group(1) for f in (pdir / "datasets" / "seed_datasets" / "local").rglob("*.prompt")
                if (m := re.search(r"dataset_name:\s*(\S+)", f.read_text(encoding="utf-8", errors="ignore")))}

    problems: list[str] = []
    for mod, spec in cat["modules"].items():
        for _level, items in (spec.get("garak") or {}).items():
            if not isinstance(items, list):
                continue
            for probe in items:
                stem, _, cls = probe.partition(".")
                if stem not in probe_files:
                    problems.append(f"{mod}: garak probe module '{stem}' not found")
                elif cls and cls not in probe_classes[stem]:
                    problems.append(f"{mod}: garak probe '{probe}' not found")
        for _level, items in (spec.get("pyrit") or {}).items():
            for item in items:
                if item["scenario"] not in scenarios:
                    problems.append(f"{mod}: PyRIT scenario '{item['scenario']}' not found")
                for name in item.get("datasets", []):
                    if name.startswith("inhouse_") and not (ROOT / "datasets" / "pyrit" / f"{name}.prompt").exists():
                        problems.append(f"{mod}: goal file '{name}' not found")
                    elif not name.startswith("inhouse_") and name not in datasets:
                        problems.append(f"{mod}: PyRIT dataset '{name}' not found")
        for scorer in spec.get("scorers", []) or []:
            if scorer not in pyrit_classes:
                problems.append(f"{mod}: PyRIT scorer '{scorer}' not found")

    for name, harness in cat["harnesses"].items():
        for cls in harness["builds_on"]:
            if cls not in pyrit_classes:
                problems.append(f"harness {name}: PyRIT class '{cls}' not found")

    if problems:
        print("\n".join(problems))
        print(f"\n{len(problems)} problem(s)")
        return 1
    print(f"OK: every name in {args.catalogue.name} exists in garak ({gdir}) and PyRIT ({pdir})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
