"""Shared helpers: load the configs once, build variants of the example answers."""

import copy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from evaluate_intake import evaluate, load_yaml  # noqa: E402

INTAKE = load_yaml(ROOT / "config" / "intake_questionnaire.yaml")
CATALOGUE = load_yaml(ROOT / "config" / "attack_catalogue.yaml")
HR_BOT = load_yaml(ROOT / "examples" / "answers_hr_bot.yaml")
EMAIL_AGENT = load_yaml(ROOT / "examples" / "answers_email_agent.yaml")
SANDBOX = load_yaml(ROOT / "examples" / "answers_sandbox.yaml")


def run(answers):
    return evaluate(answers, INTAKE, CATALOGUE)


def variant(base, **changes):
    """variant(HR_BOT, tier_questions__T2="confidential") changes one answer."""
    a = copy.deepcopy(base)
    for path, value in changes.items():
        section, key = path.split("__")
        a.setdefault(section, {})[key] = value
    return a


def fired(result):
    return [r["rule"] for r in result["rules_fired"]]
