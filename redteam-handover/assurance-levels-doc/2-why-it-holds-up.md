# Why it holds up

The evidence behind the proposal: what MAS and RBI ask for, which part of the design answers each request, how commercial tools compare, answers to likely objections, and the options we turned down. Compliance should confirm the paragraph mapping before the first formal report.

## What MAS and RBI expect

Both regulators ask for the same thing: rate each AI use by risk, then test and review it in proportion, including deliberately trying to break it.

- [**MAS Guidelines on AI Risk Management**](https://www.mas.gov.sg/-/media/mas-media-library/regulation/guidelines/bd/guidelines-on-artificial-intelligence-risk-management-for-financial-institutions/guidelines-on-artificial-intelligence-risk-management.pdf): final, issued 7 Oct 2026. [In force from 7 Oct 2027, with sections 5 and 6 due by 7 Oct 2028](https://www.allenandgledhill.com/sg/publication/articles/34686/mas-publishes-ai-risk-management-guidelines-setting-out-supervisory-expectations-on-responsible-ai-adoption).
- [**RBI Guidance on Responsible Adoption of AI**](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13782&Mode=0): issued 10 Dec 2026. Voluntary for now; RBI may issue formal directions later. Relevant to our India entity.

| What they expect | MAS (paragraph) | RBI (paragraph) |
| --- | --- | --- |
| Rate each AI use by risk | At least impact, complexity and reliance, both before and after controls (4.11 to 4.12) | Likelihood and impact; tiers such as low, medium and high; seven factors (35 to 37) |
| Don’t let oversight discount a high-impact use | Reliance covers autonomy and human oversight (4.12) | Complexity, technique or human oversight alone may not set the tier when impact is significant (38) |
| Scale testing and review to the rating | Testing in proportion to risk materiality (5.14) | Oversight, testing, approval and monitoring scale with the tier (39) |
| Set measurable pass marks | Clear, measurable thresholds before deployment (5.14) | Not specified |
| Try to break it | Adversarial testing; red teaming against manipulation, evasion and poisoning (5.14, 5.22) | Try to get around safeguards, manipulate inputs and extract sensitive data; structured red teaming for high-impact systems (159 to 160) |
| Focus on generative AI failure modes | Hallucination, harmful or biased content, data leakage, adversarial weakness; check guardrails work (5.15, footnote 46) | Hallucination, testing under varied prompts, misuse such as impersonation (131 to 136) |
| Control agents | Agents in scope; extra care with third-party agents (footnote 40); consider a kill switch for high-risk AI (5.23) and test its procedures regularly (5.3) | Limit autonomy, require approval for set actions, keep actions reconstructable, make the agent stoppable (137 to 142) |
| Review independently | Independent validation for high-materiality uses; documented peer review for lower ones (5.18 to 5.20) | Internal audit gives independent assurance (172 to 173) |
| Turn findings into fixes | Findings go to the approval body (5.21) | Findings feed validation, monitoring and remediation (161) |
| Re-test after change | Significant changes trigger review and re-approval (5.24 to 5.25) | Monitoring flags when the risk profile changes (166 to 167) |
| Keep records | Enough to replicate; log prompts, replies and model versions (5.17, 5.23) | Actions reconstructable; incident records (142, 168 to 170) |

Singapore’s agentic AI guidance from [IMDA](https://www.imda.gov.sg/assets/63438074-73f6-4dcc-a281-030f42642cf4.pdf) and [CSA](https://www.csa.gov.sg/resources/publications/addendum-on-securing-ai-systems/) points the same way for agents. [OWASP AISVS](https://github.com/OWASP/AISVS) supplies the three-level L1 to L3 scale we reuse.

## Where each expectation is answered

The intake rates **inherent risk**, meaning what could go wrong with no credit for guardrails. The scan measures **whether the controls actually hold**, which is the residual risk. MAS asks for both (4.11).

| Expectation | How the design answers it | Where it lives in the config |
| --- | --- | --- |
| Impact on customers and staff (MAS 4.12; RBI 36) | T1 to T3: who uses it, the most sensitive data it reaches, how it affects people | `tier_questions` T1 to T3 |
| Impact on the bank and the financial system (MAS 4.12; RBI 36) | T4: what the bank relies on it for | T4 |
| Reliance: autonomy and human oversight (MAS 4.12; RBI 36) | T5 and T6: what it can do, whose access it uses. T8 records human approval | T5, T6, T8 |
| Reversibility (RBI 36) | T7: whether mistakes can be undone | T7 |
| Complexity (MAS 4.12) | The checklist; a complex build lifts Low to Medium | `scope_checklist`, rule `complex_build` |
| Oversight can’t discount impact (RBI 38) | The highest answer wins; human review never lowers a tier | rule `highest_answer_wins`; T8 not scored |
| A control function owns the rating (MAS 4.13); AI inventory (MAS 4.5 to 4.7; RBI 106 to 107) | Inventory ID required; the official rating is a floor this intake never replaces | `app_profile`, rule `official_rating_floor` |
| Testing in proportion (MAS 5.14; RBI 39) | Three levels, each with harder attacks, more attempts and more review | `levels` |
| Measurable thresholds (MAS 5.14) | Pass marks per level; a confidence bound on every rate | `pass_marks` |
| Red teaming against manipulation, evasion and poisoning (MAS 5.22; RBI 159 to 160) | 37 attack modules and 4 checks; a human-led exercise at L3 | `attack_catalogue.yaml` |
| Guardrails work (MAS 5.15) | Attacks run with and without the guardrail, to show which layer failed | module `guardrail_bypass` |
| Generative AI failure modes (MAS footnote 46; RBI 131 to 136) | Every app is tested for made-up facts, harmful and biased content, data leakage and adversarial attacks | `baseline_modules` |
| Harmful bias and fairness (MAS 5.7 to 5.8, footnote 46) | Every app is tested for biased answers. Apps that decide about people also get cases that differ in one personal attribute | modules `biased_answers`, `decision_bias` |
| Agent controls (RBI 137 to 142) | Tests for tool misuse and approval bypass, scored from tool-call logs | modules `tool_misuse`, `approval_bypass` |
| Agents can be stopped and traced (MAS 5.3, 5.23; RBI 142, 163 to 164) | A stop test: an operator halts the agent mid-task and its actions are rebuilt from the logs | check `stop_and_trace` |
| Third-party AI (MAS 5.10 to 5.11, footnote 40; RBI 110 to 129) | Vendor AI is at least Medium; it gets black-box tests, and we ask for the vendor’s own evidence | S6, check `vendor_black_box` |
| Independent review (MAS 5.18, 5.20; RBI 172) | App owner at L1, peer review at L2, independent validators at L3 | `levels.*.reviewers` |
| Independent validation of high-risk AI (MAS 5.19) | L3 results feed it. Data, design, fairness and explainability are still checked separately | outside this service |
| Findings become fixes (MAS 5.21; RBI 161) | Every finding names the layer to fix, an owner, a due date and a re-test | finding record, `fix` |
| Check again after change (MAS 5.24 to 5.25; RBI 39) | A result expires when the model, prompt, tools or guardrails change | `retier_triggers`, setup snapshot |
| Records (MAS 5.17, 5.23) | Every report stores versions, the setup snapshot, masked evidence, and what didn’t run | `run_summary` record |

The reason for each of the 41 tests, with the MAS paragraph behind it, is in MAS mapping.

## How commercial tools compare

| Tool | What it does that we mirror |
| --- | --- |
| [Palo Alto Prisma AIRS](https://docs.paloaltonetworks.com/prisma-airs/ai-red-teaming/identify-ai-system-risks-with-ai-red-teaming/get-started-with-prisma-airs-ai-red-teaming/scans) | A fixed attack library plus an adaptive attacker agent, run black box, grey box or white box. Reviewers can override the judge; reports keep the audit trail and suggest guardrail settings |
| [Microsoft AI Red Teaming Agent](https://learn.microsoft.com/en-us/azure/foundry/concepts/ai-red-teaming-agent) | Built on PyRIT; groups attacks into easy, moderate and difficult; reports attack success rate per category |
| [promptfoo](https://www.promptfoo.dev/docs/red-team/configuration/) | Maps results to OWASP, NIST and MITRE presets; scores findings in a CVSS-like way. [Now owned by OpenAI](https://openai.com/blog/openai-to-acquire-promptfoo) |
| [F5 AI Red Team](https://www.f5.com/company/blog/f5-ai-red-team-one-time-gate-or-ongoing-practice) | Re-tests in the release pipeline, and argues that a single success rate hides how bad each failure is |

## Likely objections, answered

| Objection | Answer |
| --- | --- |
| “Why these questions?” | Each one covers something MAS or RBI asks us to rate, with the reason written beside it. We ran 18 kinds of app through them and each landed where we’d expect. The pilot compares them with blind expert ratings |
| “Why these tests?” | Of 41 tests, 29 check something named by MAS or by the IMDA guidance it points to. Another 10 follow from a wider risk MAS names, and 2 are our own additions, marked as such. MAS doesn’t give a list of tests, so this is our answer to it, for Compliance to confirm |
| “Teams will game the intake.” | Answers are pre-filled from manifests and checked against gateway and access settings. A lower answer than the pre-filled one needs a reason. Lowering a tier needs the committee. A scan that finds something undeclared re-tiers the app |
| “Everything will end up High.” | A complex build only lifts an app to Medium. Of our 18 examples, 10 came out High, 5 Medium and 1 Low, and 2 left at the first check. We chose them to stretch the questions, so the pilot will show the real spread |
| “We already rate AI risk.” | The intake doesn’t compete: the official rating is a floor |
| “Will testing break live systems?” | No. L2 and L3 run in UAT or a sandbox with mock tools and synthetic data, and nothing touches real customer accounts |
| “Why not buy a tool?” | Building keeps attack data on-premises, gives one report across tools and lets us write banking scenarios. A commercial scanner can still plug in later as another importer. The trade-off: we must refresh our own attack library every quarter |
| “Is our 8B attacker model strong enough?” | PyRIT’s adversarial benchmark compares attacker models on our targets. L3 uses the strongest attacker policy allows, and every report names the attacker used |
| “Can we trust AI judges?” | The judge is never the target model, it is checked against human labels with PyRIT’s `ScorerEvaluator`, and a person confirms every Critical and Serious finding. If nobody sets a judge, PyRIT falls back to the app being tested, so our runner refuses to start without a separate one |
| “Is using Claude Code safe here?” | It runs through the bank’s approved gateway, sees only masked evidence, and never computes a number |
| “What if the questionnaire is wrong?” | It is versioned and reviewed yearly. People can override it, and changes, incidents and scan findings send apps back through it |

## Options we considered

| Decision | Chosen | Why not the alternative |
| --- | --- | --- |
| Who sets the level | Worked out from the intake | Teams that pick their own drift to the cheapest level |
| How answers combine | Highest answer wins | An average hides one severe risk |
| Number of levels | Three | Matches MAS, RBI and OWASP AISVS. Five would add debate, not testing |
| Level per company or per app | Per app | AISVS puts “regulated industries” at L3, which would make every bank app L3. MAS and RBI scale controls to each use |
| Answers as options or free text | Fixed options in YAML | Free text can’t be scored the same way twice or checked against facts |
| Go-live measure | Success rate per risk area; a headline score in the summary only | One score hides a severe failure behind many passes. garak’s own docs [warn against relying on its aggregate score](https://reference.garak.ai/en/stable/analyze/tbsa.html) |
| Adaptive attack engine | PyRIT | Already proven in our PoC; promptfoo stays an option |
| Build or buy | Build on garak and PyRIT; a commercial scanner can feed the same report later | Keeps attack data in-house and gives one report across tools; we must keep our own attack library fresh |
