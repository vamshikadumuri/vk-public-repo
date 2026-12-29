# AI red teaming starter kit

An intake that decides how hard to test an AI app, a map from risks to garak and PyRIT attacks, one
report format, and a plan Claude Code can build from.

## Try it

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
make check
python tools/evaluate_intake.py examples/answers_email_agent.yaml
```

The last command prints the tier (High), the level (L3), the reasons, 21 attack modules and one check.

## Build it with Claude Code

1. Put this folder at the root of a new repository and open Claude Code there.
2. Read `PLAN.md`, mainly "Decisions people must make".
3. Run `/build-milestone M0`, then M1, and so on: a fresh session and one pull request each.

`CLAUDE.md` gives Claude Code its rules. `docs/tool-notes.md` records how garak and PyRIT really behave.

## What's here

| Path | What it is |
| --- | --- |
| `PLAN.md` | Milestones M0 to M11, each with checks that say it's done |
| `config/intake_questionnaire.yaml` | Questions, rules, levels, pass marks |
| `config/attack_catalogue.yaml` | 37 attack modules and 4 checks: why each exists (MAS), how it runs, what counts as a hit, what it needs |
| `docs/mas-mapping.md` | The MAS mapping both ways. Rebuild it with `make mapping` |
| `config/regulator_evidence.yaml` | Which report field answers which MAS or RBI paragraph |
| `tools/evaluate_intake.py` | Answers in; tier, level, modules and reasons out |
| `tools/verify_catalogue.py` | Checks every attack name against the installed tools |
| `tools/smoke_catalogue.py` | Runs every attack entry once against the mock app |
| `runners/` | Working example configs for garak and PyRIT |
| `schemas/` | The common record format, and the format of Claude's summary |
| `prompts/summary.md` | The prompt for the plain-language summary |
| `datasets/` | Our attack goals for both tools, by module, and paired cases for the fairness test |
| `examples/` | Three filled-in intakes, and 18 kinds of app with their expected tier |
| `tests/` | Everything `make check` runs, plus a mock app and recorded tool outputs |
| `.claude/` | Permissions, and the skills `/build-milestone`, `/redteam-intake`, `/redteam-report` |

## Using it on a real app

- Fill in a copy of an example. "Not sure" is a valid answer: it counts as High until someone checks.
- Answers that contradict each other are sent back with the reason.
- Test environments hold synthetic data only. Never point a scan at a live system.

## Versions

Checked on 29 Dec 2026 with garak 0.18.0 and PyRIT 1.2.1. If you run garak 0.17.1 and
PyRIT 1.0.1 today, upgrade first: some settings here don't exist in the older versions.

This kit replaces earlier copies. If your answers files say `2026.12-draft2`, change that to
`2026.12-draft3`: the questions are the same. Older files need new answers, because the
question numbers moved.
