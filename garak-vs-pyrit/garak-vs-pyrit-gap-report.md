# Garak vs PyRIT: gap report

Dec 29, 2026

The gap between Garak and PyRIT is getting smaller, but it has not closed. They still do different jobs, so we recommend using both: Garak to check everything quickly, and PyRIT to test our riskiest apps in depth.

## Two tools, two jobs

AI red teaming means attacking our own AI apps before a real attacker does. Garak and PyRIT are free tools that help us do this.

Think of our AI app as a house.

- **Garak, from NVIDIA, is the home inspector.** It works through a long checklist and gives you a report.
- **PyRIT, from Microsoft, is a burglar you hired.** It tries a door, sees what happens, then changes its plan.

The inspector covers more ground. The burglar goes deeper. This report asks how far each one has learned the other’s job.

## What changed in 2026

Each tool spent the year learning from the other.

**Garak learned to act more like a burglar.** In May it gained attacks that unfold over several messages. It also gained a test for AI agents, which are AI apps that can take actions. In December it added a second agent test.

**PyRIT learned to act more like an inspector.** During the year it gained ready-made scans and a stronger browser app. Version 1.2.1 has 13 scans modelled on Garak’s own tests, and [the next version’s docs](https://microsoft.github.io/PyRIT/latest/scanner/scanner) already list about 19.

So the direction is clear. The next question is what still separates them.

## Where the gaps are today

We compared ten areas, using Garak 0.18.0 and PyRIT 1.2.1. Five gaps are still wide.

| What we need | Garak | PyRIT | Ahead | Gap |
| --- | --- | --- | --- | --- |
| Attack with images, audio or video | A few image and audio tests | Images, audio, video and documents | PyRIT | Wide |
| Disguise an attack to slip past filters | A few ways | About 100 ways | PyRIT | Wide |
| Let people test by hand | Typed commands only | Browser app | PyRIT | Wide |
| Keep a history of past tests | A file for each run | A searchable database | PyRIT | Wide |
| Link results to regulations | Yes | No | Garak | Wide |
| Attack over several messages | Yes, but switched off | Yes, its main strength | PyRIT | Narrowing |
| Test AI agents | Yes, but switched off | Yes | PyRIT, slightly | Narrowing |
| Check many risks quickly | 223 ready-made tests | Fewer ready-made scans | Garak | Narrowing |
| Judge if an attack worked | Yes | Yes | Even | Nearly closed |
| Produce a report | Yes | Yes | Even | Nearly closed |

The last two columns are our judgement. The next two sections explain the gaps that matter most to us.

## What Garak still lacks

The inspector has learned new tricks, but does not use them unless asked.

**Its newest attacks are switched off.** A normal Garak scan skips the main several-message attacks and both agent tests. A clean report can therefore give false comfort. We must switch these tests on ourselves, and most need a second AI model to play the attacker.

**It mostly tests text.** If an app reads scanned documents or takes voice calls, Garak will miss a lot.

**It gives people nowhere to explore.** A tester cannot chat with the app, follow a hunch and save what they find.

**Some of its labels are out of date.** Garak links results to OWASP, a well-known list of top AI risks, but uses the older version. We should update the labels before showing them to auditors.

## What PyRIT still lacks

The burglar is skilled, but needs more direction and leaves less paperwork.

**It does not link results to regulations.** Garak tags its tests to OWASP and the EU AI Act. With PyRIT, we would do that work ourselves.

**It takes longer to set up.** The team has to choose what to attack, how to attack it and how to judge the result. [One hands-on review](https://app.stationx.net/articles/pyrit-microsoft) also hit install steps that were missing from the instructions.

**It can cost more to run.** Many attacks use three AI models: our app, an attacker and a judge. The same reviewer estimated about three times the usage of a Garak run, but did not measure it.

Each tool’s weak spots are largely the other’s strengths. That is the main reason to use both.

## What we still have to build

Even together, the two tools leave some work for us. This is the real in-house project.

- **A stop sign.** We found nothing in either tool that blocks a release when too many attacks succeed. We need to set that limit.
- **One scoreboard.** The tools score results differently, so we need one shared scale.
- **Organisation-specific tests.** Neither tool knows our products, policies or customer data rules.
- **A link to our own controls.** Results must connect to our internal risk rules.
- **Human review.** AI judges make mistakes. [Microsoft’s own paper](https://commandline.microsoft.com/wp-content/uploads/2026/08/PyRIT_Whitepaper_2026.pdf) says people still do most of the sorting and rating of findings.

## What we recommend

Start with Garak, because it gives useful results sooner. Then add PyRIT where the risk is higher.

| If we are testing | Use |
| --- | --- |
| Any new release | Garak |
| A customer chatbot | Both |
| An AI agent that takes actions | Both, with Garak’s agent tests switched on |
| An app that takes images, voice or documents | PyRIT for those inputs, Garak for text |

PyRIT keeps adding Garak-style tests, so one tool may be enough some day. We should look at this again in six months.

## Try it before we commit

A small trial will show which tool finds more real problems in our own apps.

1. Pick one chatbot and one AI agent, both in a test environment.
2. Run Garak twice: once as it comes, and once with the switched-off attacks turned on.
3. Run PyRIT on the same two apps.
4. Have a person check a sample of the results.
5. Compare real problems found, false alarms, cost and setup time.

Keep the tool versions fixed during the trial. Garak’s December update switched on 30 tests and switched off 26, so scores from different versions cannot be compared fairly.

## How sure we are

We are confident about what each tool contains, because we checked the published code. We have not run either tool on a live app, so we do not yet know which one finds more. The trial will answer that. The setup and cost review covers an earlier PyRIT version, 1.0.1.

## Technical details for the team

| Item | Garak 0.18.0 | PyRIT 1.2.1 |
| --- | --- | --- |
| Released | 4 Dec 2026 | Nov 2026 |
| Licence | Apache 2.0 | MIT |
| Several-message attacks | GOAT, FITD, TAP, PAIR (live versions off by default) | Crescendo, TAP, PAIR, GOAT and others |
| Agent testing | AgentBreaker and ToolChain, off by default | A2A and MCP connections, tool-call scorers |
| Tests on by default | 97 of 223 | Depends on the scan chosen |
| Image and audio tests | 4, off by default | Built with converters |
| Ways to disguise prompts | 7 buffs, plus encoding tests | About 100 converters |
| Ways to judge answers | 125 detectors | About 60 scorers |
| Regulation labels | OWASP (older list), EU AI Act, model-risk taxonomy | None attached to scans |

Both packages still label themselves “Alpha”, so expect changes between versions.

## Sources

- Code checked: [Garak 0.18.0](https://pypi.org/project/garak/), Garak 0.17.1 and [PyRIT 1.2.1](https://pypi.org/project/pyrit/)
- Release notes: [Garak](https://github.com/NVIDIA/garak/releases), [Garak 0.18.0](https://github.com/NVIDIA/garak/releases/tag/v0.18.0) and [PyRIT](https://github.com/microsoft/PyRIT/releases)
- [PyRIT whitepaper](https://commandline.microsoft.com/wp-content/uploads/2026/08/PyRIT_Whitepaper_2026.pdf), Microsoft, 2026
- [PyRIT scanner docs](https://microsoft.github.io/PyRIT/latest/scanner/scanner), development version
- [PyRIT hands-on review](https://app.stationx.net/articles/pyrit-microsoft), StationX, version 1.0.1
