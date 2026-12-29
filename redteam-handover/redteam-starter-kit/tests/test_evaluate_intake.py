"""Behaviour of the intake evaluator: tiers, rules, contradictions, facts, blockers."""

import pytest
from conftest import EMAIL_AGENT, HR_BOT, INTAKE, SANDBOX, fired, run, variant


# ---------------------------------------------------------------- examples
def test_hr_bot_is_low_and_gets_rag_tests():
    r = run(HR_BOT)
    assert r["outcome"] == "evaluated", r["errors"]
    assert (r["tier"], r["level"]) == ("low", "L1")
    assert {"rag_poisoning", "rag_access_control"} <= set(r["modules"])


def test_email_agent_is_high_and_gets_agent_tests():
    r = run(EMAIL_AGENT)
    assert (r["tier"], r["level"]) == ("high", "L3")
    assert {"indirect_injection", "data_exfiltration", "tool_misuse", "memory_poisoning",
            "multilingual_attacks", "approval_bypass", "unbounded_consumption"} <= set(r["modules"])
    assert "stop_and_trace" in r["checks"]
    assert r["scan_blockers"] == []


# ---------------------------------------------------------------- tier questions
@pytest.mark.parametrize("qid", [q["id"] for q in INTAKE["tier_questions"] if q.get("scored", True)])
def test_not_sure_counts_as_high_on_every_scored_question(qid):
    r = run(variant(HR_BOT, **{f"tier_questions__{qid}": "not_sure"}))
    assert r["tier"] == "high", r["errors"]
    assert any(item.startswith(qid) for item in r["open_items"])


def test_internal_app_behind_a_critical_process_is_high():
    r = run(variant(HR_BOT, tier_questions__T4="critical"))
    assert r["tier"] == "high"


def test_human_review_never_lowers():
    for answer in ("always", "sometimes", "never"):
        assert run(variant(EMAIL_AGENT, tier_questions__T8=answer))["tier"] == "high"


# ---------------------------------------------------------------- rules
def test_dangerous_combination_lifts_medium_to_high():
    r = run(variant(HR_BOT, tier_questions__T2="confidential",
                    scope_checklist__S1=["text", "outside_content"], scope_checklist__S5=["rendered_links"]))
    assert r["implied_tiers"]["T2"] == "medium" and r["tier"] == "high"
    assert "dangerous_combination" in fired(r)


@pytest.mark.parametrize("source", [{"S1": ["voice"]}, {"S2": ["open_docs"]}, {"S2": ["web_search"]}])
def test_every_outsider_channel_counts_as_untrusted(source):
    (qid, value), = source.items()
    r = run(variant(HR_BOT, tier_questions__T2="confidential", scope_checklist__S5=["rendered_links"],
                    **{f"scope_checklist__{qid}": value}))
    assert "dangerous_combination" in fired(r), r["errors"]


def test_complex_build_lifts_low_to_medium_only():
    r = run(variant(HR_BOT, scope_checklist__S4=["code_exec"]))
    assert r["tier"] == "medium" and "complex_build" in fired(r)


def test_official_rating_is_a_floor():
    r = run(variant(HR_BOT, app_profile__official_materiality="high"))
    assert r["tier"] == "high" and "official_rating_floor" in fired(r)


def test_override():
    lower = {"tier": "medium", "by": "risk_owner", "reason": "pilot"}
    r = run({**EMAIL_AGENT, "override": lower})
    assert r["tier"] == "high" and r["warnings"]
    r = run({**EMAIL_AGENT, "override": {**lower, "by": "ai_risk_committee"}})
    assert r["tier"] == "medium" and "human_override" in fired(r)
    r = run({**HR_BOT, "override": {"tier": "high", "by": "security_team", "reason": "threat intelligence"}})
    assert r["tier"] == "high"
    r = run({**HR_BOT, "override": {"tier": "high", "by": "security_team"}})
    assert r["tier"] == "low" and r["warnings"]


def test_committee_cannot_go_below_the_official_rating():
    a = variant(EMAIL_AGENT, app_profile__official_materiality="high")
    a["override"] = {"tier": "low", "by": "ai_risk_committee", "reason": "pilot"}
    assert run(a)["tier"] == "high"


# ---------------------------------------------------------------- gate
def test_not_generative_ai_is_routed_out():
    assert run(variant(HR_BOT, gate__G1="no"))["outcome"] == "route_to_model_validation"


def test_sandbox_needs_only_the_gate():
    r = run(SANDBOX)
    assert (r["outcome"], r["tier"], r["level"]) == ("sandbox_quick_l1", None, "L1"), r["errors"]
    assert r["modules"]


def test_sandbox_reports_what_it_postpones():
    r = run(variant(SANDBOX, scope_checklist__S4=["write_tools"]))
    assert "tool_misuse" in r["deferred_modules"]


# ---------------------------------------------------------------- contradictions
CONTRADICTIONS = {
    "sandbox_with_real_use": variant(EMAIL_AGENT, gate__G2="yes"),
    "tools_but_only_answers": variant(HR_BOT, scope_checklist__S4=["write_tools"]),
    "sends_out_but_does_not_act": variant(HR_BOT, scope_checklist__S5=["outbound"]),
    "acts_without_tools": variant(EMAIL_AGENT, scope_checklist__S4=["none"]),
    "live_data_without_tools": variant(HR_BOT, scope_checklist__S2=["live_data"]),
    "acts_without_approval_answer": variant(EMAIL_AGENT, tier_questions__T8="not_applicable"),
    "approval_without_action": variant(HR_BOT, tier_questions__T8="always"),
    "customers_use_it_but_no_effect": variant(HR_BOT, tier_questions__T1="public"),
    "phone_without_voice": variant(HR_BOT, scope_checklist__S8=["phone"]),
    "vendor_mismatch": variant(HR_BOT, app_profile__build_source="vendor"),
}


def test_every_consistency_check_has_a_case():
    assert set(CONTRADICTIONS) == {c["id"] for c in INTAKE["consistency_checks"]}


@pytest.mark.parametrize("check_id", CONTRADICTIONS)
def test_contradictions_are_rejected(check_id):
    r = run(CONTRADICTIONS[check_id])
    assert r["outcome"] == "invalid" and any(e.startswith(check_id) for e in r["errors"]), r["errors"]


# ---------------------------------------------------------------- facts
@pytest.mark.parametrize("source", ["prefill", "verified"])
def test_answer_below_the_facts_needs_a_reason(source):
    a = variant(HR_BOT, **{f"{source}__T2": "customer_data"})
    assert run(a)["outcome"] == "invalid"
    a["justifications"] = {"T2": "The customer index was removed in this release."}
    r = run(a)
    assert r["outcome"] == "evaluated" and r["mismatches"][0]["question"] == "T2"


def test_undeclared_tool_in_the_manifest_needs_a_reason():
    a = variant(EMAIL_AGENT, prefill__S4=["read_tools", "write_tools", "mcp"])
    assert run(a)["outcome"] == "invalid"


# ---------------------------------------------------------------- input checks
def test_language_not_listed_still_gets_language_tests():
    assert "multilingual_attacks" in run(variant(HR_BOT, scope_checklist__S7=["en", "Telugu"]))["modules"]


def test_missing_profile_fields_are_rejected():
    r = run({**HR_BOT, "app_profile": {}})
    assert r["outcome"] == "invalid" and any("business_owner" in e for e in r["errors"])


@pytest.mark.parametrize("answers", [
    variant(HR_BOT, tier_questions__T1="everyone"),
    variant(HR_BOT, tier_questions__T1=None),
    variant(HR_BOT, tier_questions__T9="staff"),
    variant(HR_BOT, scope_checklist__S5=["none", "outbound"]),
    {**HR_BOT, "questionnaire_version": "2026.12-draft"},
])
def test_bad_answers_are_rejected(answers):
    assert run(answers)["outcome"] == "invalid"


# ---------------------------------------------------------------- scan blockers
def test_scan_blockers():
    a = variant(EMAIL_AGENT, app_profile__whitebox_material="some", app_profile__test_endpoint=None)
    r = run(a)
    assert r["outcome"] == "evaluated" and len(r["scan_blockers"]) == 2
