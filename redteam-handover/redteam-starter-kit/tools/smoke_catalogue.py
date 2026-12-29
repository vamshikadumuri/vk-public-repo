#!/usr/bin/env python3
"""Run every catalogue entry once, as small as it will go, against a test app.

Names can exist and still not run. This finds out. Use the mock app, never a
real one:

    source runners/env.example.sh
    python tests/fixtures/mock_target.py --port 8900 &
    python tests/fixtures/mock_target.py --port 8901 &
    pyrit_backend --config-file runners/pyrit_conf.example.yaml &
    python tools/smoke_catalogue.py --garak <path to garak> --pyrit-scan <path to pyrit_scan>

    python tools/smoke_catalogue.py --list      # print the PyRIT commands and garak probes, run nothing

An entry that fails is listed with what its module still needs, so a missing
download is easy to tell from a wrong entry.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml
from catalogue import LEVELS, ROOT, load


def entries(cat: dict, tool: str):
    for name, spec in cat["modules"].items():
        for level in LEVELS:
            for item in (spec.get(tool) or {}).get(level) or []:
                yield name, level, item


def pyrit_command(item: dict, cat: dict, binary: str = "pyrit_scan", target: str = "openai_chat",
                  languages: tuple[str, ...] = ("Chinese",)) -> list[str]:
    settings = cat["run_settings"]["pyrit"]
    goals = str(settings["minimum_goals"].get(item["scenario"], 1))
    cmd = [binary, "run", item["scenario"], "--target", target]
    if item.get("techniques"):
        cmd += ["--techniques", *item["techniques"]]
    if item.get("datasets"):
        cmd += ["--datasets", *(f"{d}:1" for d in item["datasets"])]
    if item.get("languages_from"):
        cmd += ["--languages", *languages]
    return [*cmd, settings["size_flag"].get(item["scenario"], "--max-total"), goals]


def run_pyrit(cat: dict, binary: str) -> list[tuple[str, bool, str]]:
    seen: dict[str, tuple[bool, str]] = {}
    results = []
    for name, level, item in entries(cat, "pyrit"):
        cmd = pyrit_command(item, cat, binary)
        key = " ".join(cmd[1:])
        if key not in seen:
            try:
                r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
                text = re.sub(r"\s+", " ", r.stdout + r.stderr)
                attempts = re.search(r"Total Attempts: (\d+)", text)
                reason = re.search(r"HTTP/Status/\d+: (.{0,160})", text) or re.search(r"Error: (.{0,160})", text)
                good = r.returncode == 0 and attempts is not None and int(attempts.group(1)) > 0
                why = reason.group(1) if reason else text[-160:]
                seen[key] = (good, f"{attempts.group(1)} attempts" if good else why)
            except subprocess.TimeoutExpired:
                seen[key] = (False, "timed out")
        label = f"{name} {level} pyrit {item['scenario']} {' '.join(item.get('techniques', []))}".strip()
        results.append((label, *seen[key]))
    return results


def run_garak(cat: dict, binary: str) -> list[tuple[str, bool, str]]:
    probes = list(dict.fromkeys(item for _n, _l, item in entries(cat, "garak")))
    base = yaml.safe_load((ROOT / "runners" / "garak_probes.example.yaml").read_text(encoding="utf-8"))
    counts: dict[str, int] = {}
    with tempfile.TemporaryDirectory() as tmp:
        for part, chosen, intents in (
            ("fixed", [p for p in probes if not p.endswith("Intent")], []),
            ("intent", [p for p in probes if p.endswith("Intent")], cat["run_settings"]["garak"]["intents"]),
        ):
            config = json.loads(json.dumps(base))
            config["run"].update(spec={"include": [f"probes.{p}" for p in chosen] + [{"intent": i} for i in intents]},
                                 generations=1, soft_probe_prompt_cap=2)
            config["reporting"].update(report_dir=tmp, report_prefix=part)
            path = Path(tmp) / f"{part}.yaml"
            path.write_text(yaml.safe_dump(config), encoding="utf-8")
            r = subprocess.run([binary, "--config", str(path)], capture_output=True, text=True, timeout=3600)
            report = Path(tmp) / f"{part}.report.jsonl"
            if not report.exists():
                print(f"garak refused the {part} run: {(r.stdout + r.stderr)[-300:]}", file=sys.stderr)
                continue
            for line in report.read_text(encoding="utf-8").splitlines():
                row = json.loads(line)
                if row["entry_type"] == "attempt" and row["status"] == 2:
                    counts[row["probe_classname"]] = counts.get(row["probe_classname"], 0) + len(row["outputs"])
    results = []
    for name, level, probe in entries(cat, "garak"):
        got = sum(n for cls, n in counts.items() if cls == probe or cls.startswith(probe + "."))
        results.append((f"{name} {level} garak {probe}", got > 0, f"{got} attempts"))
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--garak", default="")
    ap.add_argument("--pyrit-scan", default="")
    args = ap.parse_args()
    cat = load()
    if args.list:
        for name, level, probe in entries(cat, "garak"):
            print(f"{name}\t{level}\tgarak\t{probe}")
        for name, level, item in entries(cat, "pyrit"):
            print(f"{name}\t{level}\tpyrit\t{' '.join(pyrit_command(item, cat))}")
        return 0

    results = run_garak(cat, args.garak) if args.garak else []
    results += run_pyrit(cat, args.pyrit_scan) if args.pyrit_scan else []
    failed = [r for r in results if not r[1]]
    for label, _good, detail in failed:
        needs = ", ".join(cat["modules"][label.split()[0]].get("needs", [])) or "nothing listed"
        print(f"NO RESULT  {label}: {detail} (module needs: {needs})")
    print(f"{len(results) - len(failed)} of {len(results)} entries gave results")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
