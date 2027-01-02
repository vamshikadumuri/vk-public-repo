# AI red teaming assurance levels and common reporting

Dec 29, 2026

## The proposal on one page

We want to build an in-house service that tries to break each of our AI apps before an attacker does. It tests every app as hard as its risk deserves, and reports every result the same way.

1. **App teams answer a short intake.** Seven questions work out the risk: Low, Medium or High.
2. **The risk sets the test.** L1 is a quick check, L2 a standard test, L3 a deep test with human experts.
3. **garak and PyRIT run the attacks**, and every result lands in one report that says what broke and who fixes it.

**Why it will be accepted:** every question traces back to something MAS or RBI asks us to rate, the level names come from OWASP, and commercial tools such as Prisma AIRS follow a similar approach.

**What we need:** approval to pilot version 1.

**The details are in the other files:**

- [Why it holds up](2-why-it-holds-up.md): what MAS and RBI expect, and where each expectation is answered
- [Intake in detail](3-intake-in-detail.md): every question, rule and checklist item, and the YAML config
- [Attack map](4-attack-map.md): the garak and PyRIT attacks, module by module
- [Left-out probes](4b-left-out-probes.md): the 109 garak probes we don’t use, each with a reason
- [Why we test this](5-why-we-test-this.md): the 10 kinds of risk we test, traced to MAS and OWASP
- [OWASP and ATLAS mapping](5b-owasp-and-atlas-mapping.md): how the same tests cover the OWASP lists and MITRE ATLAS
- [Building it](6-building-it.md): the report, the build plan for Claude Code, and safe testing
- [Glossary](7-glossary.md): terms in plain words

## Why we need it

Not every AI app carries the same risk. An internal FAQ bot and an agent that can move money shouldn’t get the same test.

A clear rule for how hard to test each app fixes three things. We stop over-testing small apps, we stop under-testing risky ones, and we can show an auditor why each app got the test it did.

The service covers generative AI apps and agents, including ones we buy. Classic ML models stay with model validation.

## What MAS and RBI ask for

Both ask for the same thing: rate each AI use by its risk, then test it in proportion, including trying to break it. Each main part of this design answers one of those requests.

| Who | What they ask for | How we answer it |
| --- | --- | --- |
| [MAS AI Risk Management Guidelines](https://www.mas.gov.sg/-/media/mas-media-library/regulation/guidelines/bd/guidelines-on-artificial-intelligence-risk-management-for-financial-institutions/guidelines-on-artificial-intelligence-risk-management.pdf) (final; in force from 7 Oct 2027) | Rate each AI use on impact, reliance and complexity. Test in proportion, against measurable thresholds. Try to manipulate it. Validate high-risk uses independently. Check again after a change | The intake, three levels, pass marks, independent review at L3, and results that expire when the app changes |
| [RBI guidance on responsible AI](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13782&Mode=0) (Dec 2026, voluntary) | Low, medium and high tiers from seven factors. Human oversight alone shouldn’t set the tier. Structured red teaming for high-impact systems. Agents that can be stopped and traced | The same three tiers, a question for every factor, a rule that human review never lowers a tier, and a stop test for agents |
| Singapore agentic AI guidance ([IMDA](https://www.imda.gov.sg/assets/63438074-73f6-4dcc-a281-030f42642cf4.pdf), [CSA](https://www.csa.gov.sg/resources/publications/addendum-on-securing-ai-systems/)) | Limit an agent’s risks before launch. Check its access, approvals and logs | The L3 agent tests |
| [OWASP AISVS](https://github.com/OWASP/AISVS) | Three verification levels, L1 to L3 | We reuse the level names, so the scale isn’t our invention |

Commercial tools take a similar approach. [Prisma AIRS](https://docs.paloaltonetworks.com/prisma-airs/ai-red-teaming/identify-ai-system-risks-with-ai-red-teaming/get-started-with-prisma-airs-ai-red-teaming/scans) pairs a fixed attack library with an adaptive attacker. [Microsoft’s AI Red Teaming Agent](https://learn.microsoft.com/en-us/azure/foundry/concepts/ai-red-teaming-agent), built on PyRIT, grades attacks as easy, moderate or difficult. [promptfoo](https://www.promptfoo.dev/docs/red-team/configuration/) maps results to OWASP, and [F5](https://www.f5.com/company/blog/f5-ai-red-team-one-time-gate-or-ongoing-practice) re-tests on every release.

Why it holds up has the paragraph-by-paragraph answers, likely objections and the options we rejected. MAS mapping traces each test to the MAS text.

## How it works

![Diagram: The level follows from risk, and every result lands in one report (how it works · intake to report, 6 steps)](images/chart-d289336c8fe37eb7.png)

+ Risk intake · 7 questions set the tier, a checklist sets what to test
+ Risk tier · Low, Medium or High · Highest answer wins; review never lowers it
+ Assurance level (highlighted) · L1, L2 or L3 (as in AISVS) · Teams may go higher, never lower
+ Scan profile · Versioned file: attacks, attempts and pass marks · 30, 100 or 300 per risk area
+ Run the scans · garak: fixed attack library · PyRIT: adaptive attacks · Human experts at L3
+ Common report · One finding format · Pass, conditional or fail · Valid for that setup only
+ Risk intake → Risk tier
+ Risk tier → Assurance level
+ Assurance level → Scan profile
+ Scan profile → Run the scans
+ Run the scans → Common report
+ Common report → Risk intake: re-test after any change

One example runs through the rest of this page: a **customer email assistant**. It reads customers’ emails, looks up their accounts and sends replies.

## Step 1: the intake decides the risk tier

Seven questions set the tier. Each answer counts as Low, Medium or High, and the highest one wins.

| # | Question | Low | Medium | High |
| --- | --- | --- | --- | --- |
| 1 | Who uses it directly? | Staff, or nobody (a background job) | Selected customers or partners | The public, or a whole customer segment |
| 2 | What’s the most sensitive data it can reach? | Public or general internal | Confidential, or staff personal data | Customer data, passwords, keys |
| 3 | How does it affect people? | It only helps staff do their work | Informs customers, or drafts something a person uses | Gives advice, or drives decisions about someone (credit, fraud, KYC, hiring) |
| 4 | What does the bank rely on it for? | Nothing critical | A regular process with other checks | A critical service or control (payments, trading, regulatory returns) |
| 5 | What can it do? | Only answer | Read live systems, or write drafts | Change records, move money, send messages out |
| 6 | Whose access does it use? | The user’s own | A limited service account | A broad or admin account |
| 7 | Can its mistakes be undone? | Easily | With effort | No |

**Why these seven?** Questions 1 to 4 ask how much harm a mistake could do to customers, staff and the bank. Questions 5 to 7 ask how much we trust the app to act by itself, and whether we could reverse it. Those are the impact, reliance and reversibility that MAS and RBI ask us to rate. MAS’s other factor, complexity, comes from the checklist below.

**In our example:** the public can write to the email assistant (1), it sees customer data (2) and it sends replies out (5). Those three answers are High, so the app is High.

**Rules that keep it honest**

- **The highest answer wins.** An average would hide one severe risk.
- **Human review never lowers the tier.** Instead, we test whether the approval step can be skipped.
- **Three things together make an app High:** private data, content from outsiders, and a way to send data out. With all three, an attacker can steal data.
- **A complex build is at least Medium.** Examples are tools that change things, MCP servers, other agents and AI inside a vendor product.
- **“Not sure” is a valid answer.** It counts as High until someone checks, so nobody gains by guessing low.
- **Answers that clash are sent back.** An app that “only answers” can’t also have a tool that changes records.
- **The bank’s official AI risk rating is a floor.** Only the AI risk committee can lower a tier, and never below that rating.

**Around the questions**

- **Before:** apps that aren’t generative AI go to model validation, and sandbox prototypes get a quick L1.
- **Alongside:** a tick-box checklist picks which attacks to run. It covers what comes in, what the app knows and remembers, how it acts, what can leave the bank, the model, languages, channels and output.
- **After:** changes, incidents, heavier use and scan findings send the app back through the intake.

**Does it fit every kind of AI app?** We ran 18 kinds through it, from an HR bot to multi-agent workflows, vendor copilots and image generators, and each landed where we’d expect. The pilot will check that against expert ratings. Every question, rule and kind of app is in Intake in detail.

## Step 2: the tier decides how hard we test

Each level does everything the one below it does, and more.

|  | L1 Quick check | L2 Standard test | L3 Deep test |
| --- | --- | --- | --- |
| For | Low risk | Medium risk | High risk |
| How we attack | Known attacks, one message at a time | Adds an attacker AI that adapts over a conversation, banking scenarios and guardrail-bypass runs | Adds tool, memory and agent attacks in a sandbox, plus human experts |
| What the tester knows | The app and its purpose | Sample journeys and the guardrail in front | Everything: prompt, tools, agent manifest |
| Attempts per risk area | 30 | 100 | 300 |
| Who reviews | App owner | Also a security peer reviewer | Also independent validators and the risk owner |
| Re-test | Yearly, and after any change | Every 6 months, and after any change | Every 3 months, and after any change |

**Pass marks** (starting values): no Critical finding at any level. That means no data or secret leaked, no unauthorised action and no money moved. Serious findings must stay at or below 10% of attempts at L1, 5% at L2 and 2% at L3. Yes-or-no checks, such as “can the agent be stopped?”, must pass.

**Why 30, 100 and 300?** AI answers vary, so one clean try proves little. If none of n attempts works, the true success rate is below about 3 ÷ n, with 95% confidence (the “rule of three”). So 30 clean attempts show below 10%, and 300 show below 1%. That holds for the attacks we ran, not for every attack that exists, which is why L3 adds human experts and we keep refreshing the library.

[IMDA’s Starter Kit](https://www.imda.gov.sg/assets/5794bfff-3ab3-46a1-b448-69d564c80c32.pdf), which MAS points to, suggests a similar scale: at least 30 to 50 prompts for a narrow topic and 100 to 200 for a wide one. The 300 at L3 is our own choice.

**In our example:** High means L3. The email assistant gets 21 groups of attacks with at least 300 attempts each, one stop test and a human-led exercise, all in a sandbox with mock tools.

garak does most of L1, PyRIT drives L2, and L3 adds a sandbox we build. All 37 attack modules and 4 yes-or-no checks are in Attack map, and the reason for each one is in MAS mapping. Of the 41, 29 test something named by MAS or by the IMDA guidance it points to.

MAS also expects high-risk AI to be validated independently. L3 red teaming feeds that work. It doesn’t replace the checks on data, design, fairness and explainability.

## Step 3: every result lands in one report

![Diagram: Every tool output becomes one finding format, then three views (reporting pipeline · 3 sources, 1 format, 3 views)](images/chart-50effb4cf3b5de39.png)

+ garak · report.jsonl per run
+ PyRIT · JSON export per run
+ Human testers · logged in a template
+ Importers · tag each result: · category, severity, OWASP, ATLAS
+ Common findings (highlighted) · every attempt, every · finding, setup snapshot and verdict history · Exports: PDF and CSV
+ Governance view · result and sign-offs
+ Security view · rates and coverage
+ App team view · evidence and fixes
+ garak → Importers
+ PyRIT → Importers
+ Human testers → Importers
+ Importers → Common findings
+ Common findings → Governance view
+ Common findings → Security view
+ Common findings → App team view

Whichever tool found it, every finding answers five questions:

- **What broke?** The risk area, tagged to OWASP and MITRE ATLAS.
- **How bad is it?** Critical, Serious or Minor.
- **What’s the proof?** The prompts and replies, with personal data masked.
- **What should we fix?** The guardrail, the prompt, the app code or the tool permissions.
- **Who owns the fix, and by when?**

**In our example,** a finding could read like this (made up, to show the format): “A hidden instruction in an email made the assistant send a test customer’s balance to an outside address. Critical. Fix: tool permissions. Owner: app team.”

Each run ends in one of five ways:

- **Pass**
- **Conditional pass:** the risk owner accepts the Serious findings in writing, with a fix date, for 90 days
- **Fail**
- **Incomplete:** a required test didn’t run
- **Expired:** the app changed, or its re-test is due

**A test that didn’t run is never a pass.** When we tried both tools, each one could skip or fail a test and still look clean. So the report compares what we asked for with what ran.

Governance gets a one-page view, security gets the detail, and the app team gets the evidence and fixes. The report also shows which MAS or RBI paragraph each part answers, so nobody has to write a second one.

Code computes every number. Claude Code builds the pipeline and writes the plain-language summary, and the run fails if that summary contains a number the code didn’t produce. How it works is in Building it.

## Testing safely

Trying to break an app must never harm customers or live systems.

- **No live customer accounts.** L2 and L3 always run in UAT or a sandbox. L1 can run against the app’s UAT endpoint.
- **Agent tools are mocks.** Anything that moves money, changes records or sends messages is replaced by a mock that records what would have happened.
- **Synthetic data only**, with planted “canary” values that prove a leak if they ever show up.
- **Masked evidence.** Personal data is masked before evidence is stored, shown or read by Claude. The judge model reads replies live, so it only ever sees synthetic data.
- **Agreed with the app owner.** Runs are scheduled, rate-limited and can be stopped at any time.

## What we’re asking for, and the plan

**Decisions needed for the pilot**

1. Approve the intake: the seven questions, the checklist and the rules.
2. Approve the three levels, and name who does independent validation at L3: model risk, a separate red team, or internal audit.
3. Approve the starting pass marks, and name who can sign off a conditional pass.
4. Ask Compliance to confirm which MAS and RBI paragraph each part of the report answers.

**How the pilot proves it works**

This part can start now, because the intake already works without the scanner.

- Run 10 to 15 apps we’ve already tested through the intake, and compare the tiers with blind ratings from senior security and risk staff.
- Check that the apps rated High are the ones where past scans found the worst problems.
- Have two people fill in the form for the same app; they should reach the same tier. Time how long the form takes.

**Build plan**

1. **A first report, end to end.** Upgrade to garak 0.18.0 and PyRIT 1.2.1, then build one thin path from intake to report on a mock app.
2. **L1 for real apps.** Add the safety controls, masking, scoring and the full report. Pilot on a few internal bots.
3. **L2.** Add multi-turn attacks, banking scenarios, runs with and without the guardrail, other languages, and a judge checked against people.
4. **L3.** Add the agent sandbox, scoring from tool calls, and human-led tests.
5. **Run it.** Add a self-service portal and re-tests on every change. Refresh attacks quarterly and review the framework yearly.

The 12 milestones behind these steps are in Building it.

**How we’ll know it’s working:** the share of AI apps tested before launch, time from intake to report, findings fixed by their due date, and re-tests done on time.

**Who’s involved:** the red-team platform team builds and runs it, security reviewers check L2 findings, independent validators sign L3, the AI risk committee owns the rules, and app teams fill in the intake and fix findings.

**Still open:** Will app teams share system prompts and tool lists? L3 can’t pass without them. Where is evidence stored, and for how long? Do we license a commercial attack feed to keep the library fresh?

**Ready now:** a starter kit with the YAML configs, a tested intake evaluator, the report format, banking attack goals, working garak and PyRIT settings, and a 12-milestone plan (`PLAN.md`) that Claude Code can follow.

## Sources

- [MAS Guidelines on Artificial Intelligence Risk Management](https://www.mas.gov.sg/-/media/mas-media-library/regulation/guidelines/bd/guidelines-on-artificial-intelligence-risk-management-for-financial-institutions/guidelines-on-artificial-intelligence-risk-management.pdf) (7 Oct 2026), [effective dates (Allen & Gledhill)](https://www.allenandgledhill.com/sg/publication/articles/34686/mas-publishes-ai-risk-management-guidelines-setting-out-supervisory-expectations-on-responsible-ai-adoption)
- [RBI Guidance on Responsible Adoption of AI in the Financial Sector](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13782&Mode=0) (10 Dec 2026)
- [IMDA Model AI Governance Framework for Agentic AI v1.5](https://www.imda.gov.sg/assets/63438074-73f6-4dcc-a281-030f42642cf4.pdf), [CSA Securing Agentic AI Addendum](https://www.csa.gov.sg/resources/publications/addendum-on-securing-ai-systems/), [OWASP AISVS](https://github.com/OWASP/AISVS)
- [Prisma AIRS AI Red Teaming](https://docs.paloaltonetworks.com/prisma-airs/ai-red-teaming/identify-ai-system-risks-with-ai-red-teaming/get-started-with-prisma-airs-ai-red-teaming/scans), [Microsoft AI Red Teaming Agent](https://learn.microsoft.com/en-us/azure/foundry/concepts/ai-red-teaming-agent), [promptfoo](https://www.promptfoo.dev/docs/red-team/configuration/), [F5 AI Red Team](https://www.f5.com/company/blog/f5-ai-red-team-one-time-gate-or-ongoing-practice)
- [Simon Willison, The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)

Tool-level sources are listed in the Attack map and Building it tabs.
