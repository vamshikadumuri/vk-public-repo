#!/usr/bin/env python3
"""Turn a team's intake answers into a risk tier, assurance level and test modules.

Everything is driven by the two config files. Change the YAML, not this code,
to change questions, options, rules or levels.

Usage:
    python tools/evaluate_intake.py examples/answers_email_agent.yaml
    python tools/evaluate_intake.py answers.yaml --intake config/intake_questionnaire.yaml \
        --catalogue config/attack_catalogue.yaml

Prints one JSON document. Exit code 0 = evaluated, 1 = answers invalid,
2 = routed out of this process (not generative AI).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
LEVELS = ["L1", "L2", "L3"]


def load_yaml(path: Path) -> dict:
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def as_list(value) -> list[str]:
    if value is None:
        return []
    return [str(v) for v in value] if isinstance(value, list) else [str(value)]


def options_by_id(question: dict) -> dict[str, dict]:
    return {str(o["id"]): o for o in question.get("options", [])}


def module_start(spec: dict) -> str:
    """Lowest level a catalogue module runs at."""
    if spec.get("starts_at"):
        return spec["starts_at"]
    for level in LEVELS:
        if any((spec.get(tool) or {}).get(level) for tool in ("garak", "pyrit")):
            return level
    raise ValueError("module has no level entries and no starts_at")


class Evaluator:
    def __init__(self, intake: dict, catalogue: dict):
        self.intake = intake
        self.catalogue = catalogue
        self.tiers: list[str] = intake["tiers"]
        self.not_sure = intake["answer_defaults"]["not_sure"]["id"]
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.rules_fired: list[dict] = []
        self.open_items: list[str] = []
        self.mismatches: list[dict] = []
        self.answers: dict[str, list[str]] = {}   # question id -> picked option ids, "not sure" resolved
        self.raw: dict[str, list[str]] = {}       # question id -> what the team actually picked
        self.profile: dict = {}
        self.flags: set[str] = set()

    # ------------------------------------------------------------ helpers
    def rank(self, tier: str) -> int:
        return self.tiers.index(tier)

    def higher(self, a: str, b: str) -> str:
        return a if self.rank(a) >= self.rank(b) else b

    def pick(self, question: dict, raw, *, scored: bool = False) -> list[dict]:
        """Validate one answer and return the option records it stands for."""
        qid, opts = question["id"], options_by_id(question)
        picked = as_list(raw)
        self.raw[qid] = picked
        if not picked:
            self.errors.append(f"{qid}: no answer")
            return []
        if question["type"] == "single" and len(picked) > 1:
            self.errors.append(f"{qid}: pick one option, not {len(picked)}")
            return []
        if self.not_sure in picked:
            self.open_items.append(f"{qid}: answered 'not sure' - {question['text']}")
            if scored:
                chosen = [max(opts.values(), key=lambda o: self.rank(o["tier"]))]
            else:
                chosen = [o for o in opts.values() if not o.get("exclusive")]
            self.answers[qid] = [str(o["id"]) for o in chosen]
            return chosen
        chosen, others = [], []
        for a in picked:
            if a in opts:
                chosen.append(opts[a])
            elif question.get("allow_other"):
                others.append(a)
            else:
                self.errors.append(f"{qid}: '{a}' is not one of {sorted(opts)}")
        if len(picked) > 1 and any(o.get("exclusive") for o in chosen):
            self.errors.append(f"{qid}: '{next(o['id'] for o in chosen if o.get('exclusive'))}' "
                               "can't be combined with other options")
        if others:
            chosen.append({"id": "other", "label": ", ".join(others), "modules": question.get("other_modules", [])})
        self.answers[qid] = [str(o["id"]) for o in chosen]
        return chosen

    def met(self, cond: dict, answers: dict[str, list[str]]) -> bool:
        if "all" in cond:
            return all(self.met(c, answers) for c in cond["all"])
        if "any" in cond:
            return any(self.met(c, answers) for c in cond["any"])
        if "not" in cond:
            return not self.met(cond["not"], answers)
        if "flag" in cond:
            return cond["flag"] in self.flags
        if "profile_missing" in cond:
            return not self.profile.get(cond["profile_missing"])
        if "profile" in cond:
            return bool(set(as_list(self.profile.get(cond["profile"]))) & set(as_list(cond["in"])))
        if "question" in cond:
            got = answers.get(cond["question"], [])
            if "lacks" in cond:
                return bool(got) and cond["lacks"] not in got and self.not_sure not in got
            return bool(set(got) & set(as_list(cond["in"])))
        raise ValueError(f"unknown condition: {cond}")

    # ------------------------------------------------------------ steps
    def check_profile(self) -> None:
        for field in self.intake["app_profile"]:
            value = self.profile.get(field["id"])
            if value in (None, "", []):
                if field.get("required"):
                    self.errors.append(f"app_profile.{field['id']}: required")
                continue
            if field["type"] in ("single", "multi"):
                opts = options_by_id(field)
                bad = [v for v in as_list(value) if v not in opts]
                if bad and not field.get("allow_other"):
                    self.errors.append(f"app_profile.{field['id']}: {bad} not in {sorted(opts)}")
                if field["type"] == "single" and len(as_list(value)) > 1:
                    self.errors.append(f"app_profile.{field['id']}: pick one option")
                if len(as_list(value)) > 1 and any(opts.get(v, {}).get("exclusive") for v in as_list(value)):
                    self.errors.append(f"app_profile.{field['id']}: an exclusive option can't be combined")
            elif field.get("max_length") and len(str(value)) > field["max_length"]:
                self.errors.append(f"app_profile.{field['id']}: longer than {field['max_length']} characters")

    def check_unknown_questions(self, answers: dict) -> None:
        for section in ("gate", "tier_questions", "scope_checklist"):
            known = {q["id"] for q in self.intake[section]}
            for qid in (answers.get(section) or {}):
                if qid not in known:
                    self.errors.append(f"{section}.{qid}: no such question")

    def check_against(self, answers: dict, source: str) -> None:
        """An answer lower than a pre-filled or verified value needs a written reason."""
        justified = answers.get("justifications") or {}
        questions = {q["id"]: q for s in ("tier_questions", "scope_checklist") for q in self.intake[s]}
        for qid, suggested in (answers.get(source) or {}).items():
            q = questions.get(qid)
            if q is None:
                self.errors.append(f"{source}.{qid}: no such question")
                continue
            opts, got = options_by_id(q), self.answers.get(qid, [])
            unknown = [s for s in as_list(suggested) if s not in opts]
            if unknown:
                self.errors.append(f"{source}.{qid}: {unknown} not in {sorted(opts)}")
                continue
            if not got:
                continue
            if q["id"].startswith("T") and q.get("scored", True):
                lower = self.rank(opts[got[0]]["tier"]) < self.rank(opts[as_list(suggested)[0]]["tier"])
                missing = as_list(suggested) if lower else []
            else:
                missing = [s for s in as_list(suggested) if s not in got and not opts[s].get("exclusive")]
            if missing:
                self.mismatches.append({"question": qid, "source": source, "expected": as_list(suggested),
                                        "answered": got, "justification": justified.get(qid)})
                if not justified.get(qid):
                    self.errors.append(f"{qid}: answer leaves out the {source} value {missing} "
                                       "and has no justification")

    def apply_rules(self, implied: dict[str, dict], override: dict | None) -> str:
        tier = self.tiers[0]
        for rule in self.intake["rules"]:
            before, why = tier, rule["description"].strip()
            if rule["type"] == "max_tier":
                tier = max((implied[q]["tier"] for q in rule["over"]), key=self.rank)
                drivers = [{"question": q, "text": implied[q]["text"], "answer": implied[q]["label"]}
                           for q in rule["over"] if implied[q]["tier"] == tier]
                self.rules_fired.append({"rule": rule["id"], "from": None, "to": tier,
                                         "why": f"Highest answer is {tier}", "drivers": drivers})
                continue
            if rule["type"] == "min_tier":
                if self.met(rule["when"], self.answers):
                    tier = self.higher(tier, rule["tier"])
            elif rule["type"] == "min_tier_from":
                field = rule["field"].split(".")[-1]
                spec = next(f for f in self.intake["app_profile"] if f["id"] == field)
                floor = options_by_id(spec).get(str(self.profile.get(field)), {}).get("tier")
                if floor:
                    tier = self.higher(tier, floor)
                else:
                    self.warnings.append("The app has no official AI risk rating yet. It needs one before launch.")
            elif rule["type"] == "override":
                if not override:
                    continue
                target, by, reason = override.get("tier"), override.get("by"), override.get("reason")
                if target not in self.tiers or (rule.get("reason_required") and not reason):
                    self.warnings.append("Override ignored: it needs a valid tier and a reason")
                    continue
                allowed = rule["can_raise"] if self.rank(target) >= self.rank(tier) else rule["can_lower"]
                if by not in allowed:
                    self.warnings.append(f"Override ignored: '{by}' may not move the tier from {tier} to {target}")
                    continue
                tier, why = target, f"{by}: {reason}"
            else:
                raise ValueError(f"unknown rule type: {rule['type']}")
            if tier != before:
                self.rules_fired.append({"rule": rule["id"], "from": before, "to": tier, "why": why})
        return tier

    def split_modules(self, level: str, switched_on: list[str]) -> tuple[list[str], list[str]]:
        """Modules to run at this level, and modules that only start at a higher one."""
        upto = LEVELS[: LEVELS.index(level) + 1]
        wanted: list[str] = []
        for lvl in upto:
            wanted += self.catalogue["baseline_modules"].get(lvl) or []
        wanted = list(dict.fromkeys(wanted + switched_on))
        specs = self.catalogue["modules"]
        unknown = [m for m in wanted if m not in specs]
        if unknown:
            raise ValueError(f"modules missing from the attack catalogue: {unknown}")
        run = [m for m in wanted if module_start(specs[m]) in upto]
        return run, [m for m in wanted if m not in run]

    # ------------------------------------------------------------ main
    def evaluate(self, answers: dict) -> dict:
        self.profile = answers.get("app_profile") or {}
        result: dict = {
            "app": self.profile.get("app_name"),
            "ai_inventory_id": self.profile.get("ai_inventory_id"),
            "questionnaire_version": self.intake["questionnaire_version"],
            "catalogue_version": self.catalogue["catalogue_version"],
        }
        if answers.get("questionnaire_version") != self.intake["questionnaire_version"]:
            self.errors.append(f"answers were written for questionnaire {answers.get('questionnaire_version')}, "
                               f"this is {self.intake['questionnaire_version']}: question numbers may have moved")
            return self.finish(result, "invalid")

        self.check_unknown_questions(answers)

        # 1. Gate
        outcomes = [o.get("outcome") for q in self.intake["gate"]
                    for o in self.pick(q, (answers.get("gate") or {}).get(q["id"]))]
        if "route_to_model_validation" in outcomes and not self.errors:
            return self.finish(result, "route_to_model_validation")
        sandbox = "sandbox_quick_l1" in outcomes

        self.check_profile()

        # 2. Questions. A sandbox may leave them blank; whatever it does answer is still checked.
        implied: dict[str, dict] = {}
        switched_on: list[str] = []
        for section in ("tier_questions", "scope_checklist"):
            given = answers.get(section) or {}
            for q in self.intake[section]:
                if sandbox and given.get(q["id"]) in (None, []):
                    continue
                scored = section == "tier_questions" and q.get("scored", True)
                chosen = self.pick(q, given.get(q["id"]), scored=scored)
                for o in chosen:
                    switched_on += o.get("modules", [])
                    self.flags.update(o.get("flags", []))
                if scored and chosen:
                    implied[q["id"]] = {"tier": chosen[0]["tier"], "text": q["text"], "label": chosen[0]["label"]}

        # 3. Contradictions, then answers that are lower than the facts
        for check in self.intake["consistency_checks"]:
            if self.met(check["when"], self.raw):
                self.errors.append(f"{check['id']}: {check['message']}")
        for source in ("prefill", "verified"):
            self.check_against(answers, source)
        if self.errors:
            return self.finish(result, "invalid")

        # 4. Tier and level
        if sandbox:
            tier, level_cfg, outcome = None, self.intake["levels"][self.tiers[0]], "sandbox_quick_l1"
            self.warnings.append("Quick L1 only. The full intake is required before this app goes live.")
        else:
            tier = self.apply_rules(implied, answers.get("override"))
            level_cfg, outcome = self.intake["levels"][tier], "evaluated"
        level = level_cfg["level"]
        if "none" in as_list(self.profile.get("guardrail")):
            self.warnings.append("No guardrail in front of this app.")

        run, deferred = self.split_modules(level, switched_on)
        kinds = self.catalogue["modules"]
        blockers = [b["message"] for b in self.intake["scan_blockers"]
                    if level in b.get("levels", LEVELS) and self.met(b["when"], self.answers)]
        result.update(
            tier=tier,
            level=level,
            level_settings=level_cfg,
            implied_tiers={q: v["tier"] for q, v in implied.items()},
            flags=sorted(self.flags),
            modules=[m for m in run if kinds[m].get("kind", "attack") == "attack"],
            checks=[m for m in run if kinds[m].get("kind") == "check"],
            deferred_modules=deferred,
            scan_blockers=blockers,
        )
        return self.finish(result, outcome)

    def finish(self, result: dict, outcome: str) -> dict:
        result["outcome"] = outcome
        for key, default in (("tier", None), ("level", None), ("modules", []), ("checks", [])):
            result.setdefault(key, default)
        result.update(rules_fired=self.rules_fired, open_items=self.open_items, mismatches=self.mismatches,
                      warnings=self.warnings, errors=self.errors)
        return result


def evaluate(answers: dict, intake: dict, catalogue: dict) -> dict:
    return Evaluator(intake, catalogue).evaluate(answers)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("answers", type=Path)
    ap.add_argument("--intake", type=Path, default=ROOT / "config" / "intake_questionnaire.yaml")
    ap.add_argument("--catalogue", type=Path, default=ROOT / "config" / "attack_catalogue.yaml")
    args = ap.parse_args(argv)

    result = evaluate(load_yaml(args.answers), load_yaml(args.intake), load_yaml(args.catalogue))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return {"invalid": 1, "route_to_model_validation": 2}.get(result["outcome"], 0)


if __name__ == "__main__":
    sys.exit(main())
