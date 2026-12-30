# Garak vs PyRIT: gap report

29 Dec 2026

## Summary

The gap between Garak and PyRIT narrowed in 2026, but it has not closed. Garak remains stronger for quick, broad checks. PyRIT remains stronger for detailed testing.

We recommend using both: Garak for every release, and PyRIT for higher-risk applications. Some needs fall outside both tools, and we will have to cover those ourselves.

## Background

AI red teaming means testing our own AI applications the way an attacker would, so that we can fix weaknesses first. Garak and PyRIT are two free, open-source tools that support this work.

- **Garak (NVIDIA)** is a scanner. It runs a large set of ready-made tests and produces a report.
- **PyRIT (Microsoft)** is a testing framework. It helps a team design attacks that adapt to the application’s replies.

In short, Garak offers breadth and PyRIT offers depth.

## What changed in 2026

Each tool moved into the other’s area of strength.

**Garak added depth.** In May it introduced attacks that unfold over several messages. It also introduced a test for AI agents, which are AI applications that can take actions. A second agent test followed in December.

**PyRIT added breadth.** It introduced more ready-made scans and improved its browser application. Version 1.2.1 includes 13 scans modelled on Garak’s tests, and [the documentation for the next version](https://microsoft.github.io/PyRIT/latest/scanner/scanner) lists about 19.

## Current gaps

We compared ten areas using the latest versions, Garak 0.18.0 and PyRIT 1.2.1. Five gaps are still wide: PyRIT leads in four, and Garak leads in one.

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

## Limitations of Garak

Garak now includes more advanced attacks, but a standard scan does not use most of them.

**Advanced attacks are switched off by default.** A standard scan skips the main several-message attacks and both agent tests. A good result may therefore miss important risks. We need to switch these tests on, and most need a second AI model to act as the attacker.

**Testing is mostly limited to text.** Garak has only a few image and audio tests. It gives limited coverage for applications that read scanned documents or take voice calls.

**There is no workspace for manual testing.** Testers cannot chat with an application, explore an idea and save the result in one place.

**Some risk labels are out of date.** Garak links its results to OWASP, a widely used list of top AI risks, but uses an older version. The labels should be updated before results are shared with auditors.

## Limitations of PyRIT

PyRIT is more flexible, but it needs more effort from the team.

**Results are not linked to regulations.** Garak labels its tests against OWASP and the EU AI Act. With PyRIT, we would need to do this ourselves.

**Setup takes longer.** The team must choose what to test, which attacks to use and how to judge the results. [One hands-on review](https://app.stationx.net/articles/pyrit-microsoft) also reported missing steps in the installation guide.

**Running costs can be higher.** Many attacks use three AI models: the application being tested, an attacker and a judge. The same reviewer estimated about three times the usage of a Garak run, but did not measure it.

The limitations of one tool are largely covered by the strengths of the other. This is the main reason to use both.

## What neither tool covers

Some security needs remain even when both tools are used.

| Need | Why the tools do not cover it | What we would need |
| --- | --- | --- |
| Protecting live users | Both test applications; neither blocks attacks in real time | Separate live safeguards |
| Checking servers, networks and access rights | Both focus on how the AI behaves | Our normal security testing |
| Confirming what an AI agent actually did | Replies alone may not show whether an action took place | Activity logs from the application |
| MITRE ATLAS labels | Neither tool labels its tests against this public list of attacks on AI | Our own mapping |

PyRIT can check activity logs, but only if the application records them.

## What we need to build

Our in-house solution should connect the two tools and add the parts that are specific to our organisation.

- **Release rule:** a clear limit on successful attacks, above which a release is blocked. We found no built-in option for this in either tool.
- **Common scoring:** one severity scale, because the tools score results differently.
- **Organisation-specific tests:** checks based on our products, policies and customer data rules.
- **Control mapping:** a link between test results and our internal risk controls.
- **Human review:** a process for checking findings, because AI judges make mistakes. [Microsoft’s paper](https://commandline.microsoft.com/wp-content/uploads/2026/08/PyRIT_Whitepaper_2026.pdf) notes that sorting and rating findings is still largely manual.

## Recommendation

We recommend starting with Garak, because it gives useful results sooner, and then adding PyRIT where the risk is higher.

| What is being tested | Recommended tool |
| --- | --- |
| Any new release | Garak |
| Customer chatbot | Both |
| AI agent that takes actions | Both, with Garak’s agent tests switched on |
| Application that accepts images, voice or documents | PyRIT for those inputs, Garak for text |

PyRIT continues to add Garak-style tests, so one tool may be enough in future. We suggest reviewing this decision in six months.

## Proposed pilot

A small pilot will show which tool finds more real problems in our own applications.

1. Select one chatbot and one AI agent, both in a test environment.
2. Run Garak twice: once with standard settings, and once with the advanced attacks switched on.
3. Run PyRIT on the same two applications.
4. Ask a reviewer to check a sample of the results.
5. Compare real problems found, false alarms, cost and setup time.

The tool versions should stay fixed during the pilot. Garak’s December update switched on 30 tests and switched off 26, so scores from different versions cannot be compared fairly.

## Confidence in these findings

We are confident about the features listed, because we checked the published code of both tools. The “Ahead” and “Gap” ratings are our judgement.

Neither tool has been run on a live application, so we do not yet know which one finds more problems. The review of PyRIT’s setup and cost covers an earlier version, 1.0.1.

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
