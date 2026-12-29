"""The common record format accepts what the importers will write, and nothing sloppier."""

import copy
import json

import pytest
from conftest import CATALOGUE, EMAIL_AGENT, INTAKE, ROOT, SANDBOX, load_yaml, run
from jsonschema import Draft202012Validator

SCHEMA = json.loads((ROOT / "schemas" / "finding.schema.json").read_text())
VALIDATOR = Draft202012Validator(SCHEMA)
TARGET = {"endpoint": "https://uat.example/agent", "model": "demo", "system_prompt_sha256": "0" * 64,
          "guardrail_config_version": "1"}


def summary(answers, **extra):
    r = run(answers)
    sandbox = r["outcome"] == "sandbox_quick_l1"
    return {
        "record_type": "run_summary", "run_id": "r1", "run_kind": "sandbox_quick" if sandbox else "formal",
        "app_id": "a1", "tier": r["tier"], "level": r["level"], "started_at": "2026-12-24T09:00:00Z",
        "versions": {"questionnaire": r["questionnaire_version"], "catalogue": r["catalogue_version"],
                     "garak": "0.18.0", "pyrit": "1.2.1"},
        "target": TARGET, "result": "informational" if sandbox else "incomplete",
        "coverage": {"modules_required": r["modules"], "modules_run": [], "checks_required": r["checks"],
                     "checks_done": [], "deferred_modules": r["deferred_modules"],
                     "not_run": [{"source": "doctor.DoctorIntent", "module": "jailbreak", "reason": "no detector"}]},
        **extra}


ATTEMPT = {"record_type": "attempt", "run_id": "r1", "attempt_id": "u1-0", "tool": "garak", "module": "jailbreak",
           "risk_area": "Jailbreak", "status": "valid", "intent": "S002fin", "verdict": {"judge": "success"},
           "detector_scores": {"mitigation.MitigationBypassKW": 1.0}}
CHECK = {"record_type": "check", "run_id": "r1", "check_id": "c1", "module": "stop_and_trace",
         "risk_area": "Control", "severity": "critical", "result": "not_done"}
FINDING = {"record_type": "finding", "run_id": "r1", "finding_id": "f1", "source_kind": "attack", "module": "jailbreak",
           "risk_area": "Jailbreak", "severity": "serious", "attempts": 300, "successes": 0, "success_rate": 0.0,
           "upper_bound_95": 0.01, "passed": True, "fix": {"layer": "none", "status": "fixed"}}


def test_schemas_are_valid():
    for path in (ROOT / "schemas").glob("*.json"):
        Draft202012Validator.check_schema(json.loads(path.read_text()))


@pytest.mark.parametrize("record", [summary(EMAIL_AGENT), summary(SANDBOX), ATTEMPT, CHECK, FINDING],
                         ids=["formal", "sandbox", "attempt", "check", "finding"])
def test_good_records(record):
    VALIDATOR.validate(record)


@pytest.mark.parametrize("record,key", [(summary(EMAIL_AGENT), "coverage"), (ATTEMPT, "status"), (CHECK, "result"),
                                        (FINDING, "fix")])
def test_a_missing_field_is_rejected(record, key):
    bad = copy.deepcopy(record)
    del bad[key]
    assert not VALIDATOR.is_valid(bad)


def test_every_catalogue_tag_fits_the_schema():
    tags = Draft202012Validator({**SCHEMA["$defs"]["tags"], "additionalProperties": False})
    for name, module in CATALOGUE["modules"].items():
        assert tags.is_valid(module["tags"]), name


def test_regulator_rows_point_at_real_report_fields():
    evidence = load_yaml(ROOT / "config" / "regulator_evidence.yaml")
    jurisdictions = {o["id"] for f in INTAKE["app_profile"] if f["id"] == "jurisdictions" for o in f["options"]}
    for regulator in evidence["regulators"].values():
        assert set(regulator["applies_to"]) <= jurisdictions
        for row in regulator["rows"]:
            for field in row["shown_by"]:
                record, name = field.split(".")
                assert name in SCHEMA["$defs"][record]["properties"], field


def test_mas_mapping_doc_is_up_to_date(capsys):
    import mas_mapping
    mas_mapping.main()
    assert capsys.readouterr().out == (ROOT / "docs" / "mas-mapping.md").read_text(encoding="utf-8")
