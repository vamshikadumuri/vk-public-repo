---
name: redteam-intake
description: Turn an app's intake answers into its risk tier, assurance level, attack modules and checks, and explain why. Use when someone hands over intake answers or asks what an app should be tested with.
argument-hint: "[answers.yaml]"
---

# Intake to test plan

1. Find the answers file: `$ARGUMENTS`, or ask. It has the shape of `examples/answers_email_agent.yaml`.
2. Run `python tools/evaluate_intake.py <answers.yaml>`.
   - Exit code 1: the answers are incomplete or contradict each other. List each error in plain
     words and who can fix it. Stop.
   - Exit code 2: it isn't generative AI. Say it goes to model validation. Stop.
3. Explain the result: the tier, the level, and the answers that caused it (`rules_fired`). Never
   change the tier or argue it down.
4. List what still needs a person: `open_items` ("not sure" answers), `warnings`, `mismatches`, and
   `scan_blockers`. A scan can't start while a blocker is open.
5. Show the attack modules and the checks as two lists. For each module, say what it tries, from
   `config/attack_catalogue.yaml`, and its `success_when`. Say which are ready, which need setup (list
   the `needs`) and which need a harness. `tools/catalogue.py` works that out.
6. If `python -m redteam plan` exists, offer to write the scan profile. Don't start a scan.
7. Close with the minimum attempts per risk area, who must review, and the retest date rule.
