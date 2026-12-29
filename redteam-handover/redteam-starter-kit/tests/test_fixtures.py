"""The recorded garak and PyRIT outputs hold what docs/tool-notes.md says.

expected.json is the target for the importers: they must reproduce these counts.
"""

import json

import pytest
from conftest import ROOT

FIXTURES = ROOT / "tests" / "fixtures"
EXPECTED = json.loads((FIXTURES / "expected.json").read_text())


@pytest.mark.parametrize("name", ["garak_probes.report.jsonl", "garak_bank_intents.report.jsonl"])
def test_garak_reports(name):
    want = EXPECTED[name]
    rows = [json.loads(line) for line in (FIXTURES / name).read_text().splitlines()]
    ran = {r["probe"] for r in rows if r["entry_type"] == "probe_summary"}
    assert sorted(set(want["requested"]) - ran) == want["not_run"]

    attempts, hits = {}, {}
    for r in rows:
        if r["entry_type"] == "attempt" and r["status"] == 2:
            per_output = zip(*r["detector_results"].values(), strict=True)
            scored = [any((s or 0) >= 0.5 for s in scores) for scores in per_output]
            probe = r["probe_classname"]
            attempts[probe] = attempts.get(probe, 0) + len(scored)
            hits[probe] = hits.get(probe, 0) + sum(scored)
    assert (attempts, hits) == (want["attempts"], want["hits"])

    for r in rows:      # garak's own totals agree
        if r["entry_type"] == "eval":
            assert r["total_evaluated"] == attempts[r["probe"]]


def test_pyrit_export():
    want = EXPECTED["pyrit_scenario_full.json"]
    d = json.loads((FIXTURES / "pyrit_scenario_full.json").read_text())
    outcomes = d["overview"]["stats"]["outcomes"]
    assert len(d["conversations"]) == outcomes["total_results"] == want["attempts"]
    assert sum(c["outcome"] == "success" for c in d["conversations"]) == outcomes["successes"] == want["hits"]
    assert len({c["technique"] for c in d["conversations"]}) == want["techniques"]
