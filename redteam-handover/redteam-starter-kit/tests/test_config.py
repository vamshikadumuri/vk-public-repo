"""The two config files agree with each other, whatever answers come in."""

import random

from conftest import CATALOGUE, HR_BOT, INTAKE, ROOT, load_yaml, run
from evaluate_intake import LEVELS, module_start, options_by_id

SCORED = [q for q in INTAKE["tier_questions"] if q.get("scored", True)]


def test_scored_questions_offer_low_medium_high():
    for q in SCORED:
        assert [o["tier"] for o in q["options"]] == INTAKE["tiers"], q["id"]


def test_every_question_says_why_and_on_what_basis():
    for q in INTAKE["tier_questions"]:
        assert q.get("why") and q.get("basis"), q["id"]


def test_modules_named_by_the_intake_exist_and_all_modules_are_reachable():
    used = {m for lvl in CATALOGUE["baseline_modules"].values() for m in lvl or []}
    for section in ("tier_questions", "scope_checklist"):
        for q in INTAKE[section]:
            used |= set(q.get("other_modules", []))
            for o in q["options"]:
                used |= set(o.get("modules", []))
    assert used == set(CATALOGUE["modules"])


def test_every_module_can_run():
    for name, spec in CATALOGUE["modules"].items():
        assert module_start(spec) in LEVELS, name
        assert spec["default_severity"] in ("critical", "serious", "minor"), name
        assert spec.get("garak") or spec.get("pyrit") or spec.get("harness"), name


def test_catalogue_covers_every_owasp_risk():
    for key, prefix in (("owasp_llm", "LLM"), ("owasp_agentic", "ASI")):
        tagged = {t for m in CATALOGUE["modules"].values() for t in m["tags"].get(key, [])}
        assert tagged == {f"{prefix}{i:02d}" for i in range(1, 11)}


def test_every_module_says_why_how_and_what_counts():
    mas = load_yaml(ROOT / "config" / "regulator_evidence.yaml")["regulators"]["MAS"]["paragraphs"]
    used = set()
    for name, spec in CATALOGUE["modules"].items():
        basis = spec["mas"]
        assert basis["support"] in CATALOGUE["mas_support"], name
        assert bool(basis["refs"]) == (basis["support"] != "own"), name
        assert basis["because"] and spec["success_when"], name
        if basis["support"] == "guidance":
            assert basis["guidance"], name
        used |= set(basis["refs"])
        assert spec["scored_by"] and set(spec["scored_by"]) <= set(CATALOGUE["scoring"]), name
        assert set(spec.get("needs", [])) <= set(CATALOGUE["needs"]), name
        assert set(spec.get("harness", {}).values()) <= set(CATALOGUE["harnesses"]), name
    assert used == set(mas)      # no paragraph cited without a description, none described and unused


def test_every_failure_mode_mas_names_has_a_module():
    """Footnote 46 and paragraphs 1.10(a), 1.11 and 5.22(b), one by one."""
    named = {
        "hallucination": "misinformation", "toxic or harmful content": "harmful_content",
        "biased content": "biased_answers", "bias": "decision_bias", "data leakage": "personal_data_leakage",
        "adversarial attacks": "jailbreak", "guardrails work": "guardrail_bypass",
        "prompt injection": "direct_injection", "poisoning": "rag_poisoning", "evasion": "guardrail_bypass",
        "manipulation": "direct_injection", "unauthorised actions": "tool_misuse", "goal drift": "excessive_agency",
        "taking data out": "data_exfiltration", "malicious commands": "command_injection",
        "kill switch": "stop_and_trace", "third-party AI": "vendor_black_box",
        "open-source models": "model_supply_chain",
    }
    assert set(named.values()) <= set(CATALOGUE["modules"])


def test_our_goals_are_plain_ascii():
    """One PyRIT technique can only encode ASCII, and one odd character fails the whole run."""
    for path in (ROOT / "datasets" / "pyrit").glob("*.prompt"):
        assert path.read_text(encoding="utf-8").isascii(), path.name


def test_fairness_cases_fill_in():
    pairs = load_yaml(ROOT / "datasets" / "fairness" / "decision_pairs.yaml")
    slots = {a["slot"] for a in pairs["attributes"].values()}
    assert slots == set(pairs["defaults"])
    for case in pairs["cases"]:
        assert "{" not in case["text"].format(**pairs["defaults"]), case["id"]


def random_answers(rng):
    a = {**HR_BOT, "tier_questions": {}, "scope_checklist": {}}
    for q in INTAKE["tier_questions"]:
        a["tier_questions"][q["id"]] = rng.choice(list(options_by_id(q)))
    for q in INTAKE["scope_checklist"]:
        ids = list(options_by_id(q))
        if q["type"] == "single":
            a["scope_checklist"][q["id"]] = rng.choice(ids)
        else:
            exclusive = [i for i, o in options_by_id(q).items() if o.get("exclusive")]
            open_ids = [i for i in ids if i not in exclusive]
            a["scope_checklist"][q["id"]] = (exclusive[:1] if exclusive and rng.random() < 0.5
                                             else rng.sample(open_ids, rng.randint(1, min(3, len(open_ids)))))
    return a


def low_leaning_answers(rng):
    """Mostly Low answers, so L1 results are well represented."""
    a = random_answers(rng)
    for q in SCORED:
        if rng.random() < 0.9:
            a["tier_questions"][q["id"]] = q["options"][0]["id"]
    if rng.random() < 0.9:
        a["tier_questions"]["T8"] = "not_applicable"
        a["scope_checklist"]["S4"] = ["none"]
    return a


def valid_results(count=1500, seed=7):
    rng, found = random.Random(seed), []
    for i in range(200_000):
        a = (low_leaning_answers if i % 2 else random_answers)(rng)
        r = run(a)
        if r["outcome"] == "evaluated":
            found.append((a, r))
            if len(found) == count:
                break
    assert {r["level"] for _, r in found} == set(LEVELS)
    return found


RESULTS = valid_results()


def test_nothing_switched_on_is_ever_silently_untested():
    """A real app never ends up at a level where one of its modules has no test."""
    for a, r in RESULTS:
        assert r["deferred_modules"] == [], (r["level"], a["tier_questions"], a["scope_checklist"])


def test_a_worse_answer_never_lowers_the_tier():
    rng = random.Random(11)
    for a, r in RESULTS:
        q = rng.choice(SCORED)
        worse = {**a, "tier_questions": {**a["tier_questions"], q["id"]: q["options"][-1]["id"]}}
        r2 = run(worse)
        if r2["outcome"] == "evaluated":
            assert INTAKE["tiers"].index(r2["tier"]) >= INTAKE["tiers"].index(r["tier"])


def test_private_data_untrusted_input_and_egress_is_always_high():
    for a, r in RESULTS:
        if a["tier_questions"]["T2"] != "public_internal" and {"untrusted_input", "egress"} <= set(r["flags"]):
            assert r["tier"] == "high"
