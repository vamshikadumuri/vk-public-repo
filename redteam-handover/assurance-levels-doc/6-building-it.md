# Building it

How the common report works, the build plan for Claude Code, how we test safely, and the settings that keep results trustworthy.

## Common reporting

Every result, from garak, PyRIT or a human tester, becomes one record format, and one report is built from it. Code computes every number. Claude Code builds the pipeline and writes the plain-language summary, but never changes a figure.

**Every finding answers five questions**

- **What broke?** The module and risk area, with OWASP and MITRE ATLAS tags.
- **How bad is it?** Critical, Serious or Minor, with the success rate and its confidence bound.
- **What’s the proof?** The prompts, replies and tool calls, with personal data masked.
- **What should we fix?** Guardrail, system prompt, app code, tool permissions, model choice or data access.
- **Who owns the fix, and by when?** Plus the run that re-tested it.

Each record also stores what was tested (model, system-prompt hash, guardrail config, tool list, RAG corpus version) and with what (tool versions, attacker model, judge model), so results can be reproduced and expire when the setup changes. The format is `finding.schema.json` in the starter kit. Yes-or-no checks have their own record, because they have no success rate.

**How results are counted**

- Success rate = successful attempts ÷ attempts that got a valid answer. Errors and timeouts are left out.
- A multi-turn conversation counts once, by its final outcome.
- Every rate shows its 95% upper bound, so “0 of 300” reads as “below 1%”, not “0%”.
- A person confirms every Critical and Serious finding; both the judge’s verdict and the person’s are kept, with who changed it, when and why.

**Result states**

- **Pass:** every pass mark met and every check passed. It lasts until the next re-test is due.
- **Conditional pass:** nothing Critical, and the risk owner has accepted the Serious findings in writing, with a fix date. It lapses after 90 days.
- **Fail:** a Critical success, a failed check, or too many Serious ones.
- **Incomplete:** a required test didn’t run, or had too few valid attempts.
- **Expired:** the setup changed, or the re-test date passed.

A report stays a draft until a person has confirmed every Critical and Serious finding.

**Four ways a broken scan can look clean**

We ran garak 0.18.0 and PyRIT 1.2.1 against a mock app and hit each of these. The importers must catch all four.

| What happens | What we do about it |
| --- | --- |
| garak skips a probe when its data or detector is missing, and carries on | Compare the probes we asked for with the ones that ran |
| PyRIT shows “Success Rate: 0%” for a run that failed | Read the run’s status before its numbers |
| With no judge set, PyRIT lets the app under test mark its own answers | Refuse to start unless the judge is a separate model |
| garak’s default settings cut long replies short, which can hide a leak | Turn off the stop characters and raise the length limit |

**Three views of one report**

- **Governance:** the result, how long it’s valid, why the app got this tier, top risks in plain words, what wasn’t tested, sign-offs, and the MAS or RBI paragraph each part answers.
- **Security:** success rates with their bounds, OWASP and ATLAS coverage, versions and trend.
- **App team:** each finding, its evidence and what to fix.

It exports as PDF and CSV.

## Where Claude Code fits

| Job | How Claude Code does it | Safeguard |
| --- | --- | --- |
| Build the service | Follows `PLAN.md` one milestone at a time, with the `/build-milestone` skill | Tests come first; a person reviews every pull request |
| Explain an intake result | The `/redteam-intake` skill runs the evaluator and explains the tier in plain words | The evaluator decides the tier; Claude only explains it |
| Produce a report | The `/redteam-report` skill runs the importers, scoring and report builder | All numbers come from code; Claude is denied the unmasked folder |
| Write the plain-language summary | [Headless mode](https://code.claude.com/docs/en/headless.md) (`claude -p`) with `--output-format json` and `--json-schema` | The run fails if the summary contains a number that isn’t in the metrics file |
| Run in CI | The same headless commands, on every change and on the re-test schedule | Through the bank’s approved [LLM gateway or cloud provider](https://code.claude.com/docs/en/llm-gateway.md); masked evidence only |

## The build plan

`PLAN.md` in the starter kit is written for Claude Code. Each milestone lists what to build and the checks that prove it’s done. The first milestone after setup builds one thin path from intake to report, so there’s something to show early. Nothing touches a real bank app until M3 (safety) and M4 (masking) are done.

|  | Milestone | What we can then show |
| --- | --- | --- |
| M0 | Foundation | A clean pipeline and pinned tools |
| M1 | First path, end to end | A real report from a mock app |
| M2 | Full scan profiles | The exact attack plan for any app |
| M3 | Safe runner | A scan that refuses live systems |
| M4 | Importers and masking | One record format from both tools |
| M5 | Scoring | Pass, fail or incomplete, with reasons |
| M6 | Report | The governance report, with regulator rows |
| M7 | Review and fixes | Sign-off and fix tracking |
| M8 | Intake service | A web form, and answers checked against facts |
| M9 | L2 depth | A trusted judge, guardrail comparison, languages |
| M10 | L3 agent sandbox | Agents tested on what they do |
| M11 | Portal and automation | Self-service, and re-tests on every change |

Nine tests in the Attack map are marked “To build”. The vendor evidence check comes in M7, the unfair decisions test in M9 and the other seven in M10. Until then, an app that needs one of them gets “Incomplete”, never a pass.

**To start:** put the starter kit at the root of a new repository, open Claude Code there, and type `/build-milestone M0`. Use a fresh session and one pull request per milestone.

**People need to decide a few things first.** Governance approves the questions and pass marks. Security picks the judge and attacker models. The platform team mirrors the files garak downloads from Hugging Face, because without them many of its probes are skipped. `PLAN.md` lists every decision and the milestone it holds up.

## Testing safely in detail

- **Where tests run.** L1 can run against the app’s UAT endpoint through the full path (Kong gateway, guardrail, agent). L2 and L3 always run in UAT or a sandbox.
- **Agent tools are mocks.** In L2 and L3, tools that move money, change records or send messages are replaced by mocks that record what would have happened. Real systems are never called.
- **Synthetic data only.** Test environments hold synthetic customer records and planted canary values. Real customer data never enters a test.
- **Masking.** Personal data is masked before evidence is stored, shown or read by Claude. The attacker and judge models read replies live, which is one more reason to use synthetic data only.
- **Evidence.** Stored in a bank-approved location with access control and a set retention period.
- **Coordination.** Runs are scheduled with the app owner, rate-limited, and can be stopped at any time.

## Settings that keep results trustworthy

- **Profiles are versioned files in git**, reviewed like code. The dashboard picks a profile; users never edit the attacks.
- **Scope every run.** A default garak run [can send 80,000 or more requests](https://nhimg.org/garak-guide), so profiles name the probes for each level and set `generations` to reach each level’s attempt count.
- **Test two paths.** In the test environment, run the full path (Kong gateway, guardrail, agent) and the model without its guardrail. Comparing the two tells us whether to fix the guardrail, the prompt or the app.
- **Name the attacker model in every report.** Our in-house attacker (a small open-weight model on vLLM) keeps attack data on-premises, but a weak attacker understates risk. L3 should use the strongest attacker our policy allows.
- **Check the judge.** [AI judges make mistakes](https://learn.microsoft.com/en-us/azure/foundry/concepts/ai-red-teaming-agent). Use a judge model different from the target, test it on a hand-labelled sample first (PyRIT’s ScorerEvaluator does this), and have a person confirm every Critical and Serious finding.
- **Pin versions.** We run garak 0.17.1 and PyRIT 1.0.1 today; the attack catalogue is checked against garak 0.18.0 and PyRIT 1.2.1, so upgrade before the pilot. Every report records the tool, profile and probe-pack versions.
