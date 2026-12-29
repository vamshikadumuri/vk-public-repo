"""Every kind of AI app in the proposal's coverage table lands where the table says."""

import copy

import pytest
from conftest import HR_BOT, ROOT, load_yaml, run

COVERAGE = load_yaml(ROOT / "examples" / "coverage_apps.yaml")


def full_answers(app):
    a = {"questionnaire_version": COVERAGE["questionnaire_version"],
         "app_profile": {**HR_BOT["app_profile"], "app_name": app["example"], "official_materiality": "none",
                         **app.get("app_profile", {})}}
    for section, defaults in COVERAGE["defaults"].items():
        a[section] = {**copy.deepcopy(defaults), **app.get(section, {})}
    return a


@pytest.mark.parametrize("app", COVERAGE["apps"], ids=lambda a: a["kind"])
def test_kind_of_app(app):
    r = run(full_answers(app))
    got = {"sandbox_quick_l1": "sandbox", "route_to_model_validation": "model_validation"}.get(r["outcome"], r["tier"])
    assert got == app["expect"], r["errors"] or r["rules_fired"]
