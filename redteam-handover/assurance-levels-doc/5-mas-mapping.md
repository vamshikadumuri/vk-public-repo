# MAS mapping

This tab shows why each test in the Attack map exists. Of our 41 tests, 15 check something MAS names itself, 14 check something named in IMDA guidance that MAS points to, 10 follow from a wider risk MAS names, and 2 are our own additions.

**What we can safely say**

- MAS names the risks and asks for red teaming. It doesn’t name garak, PyRIT, our 41 tests or the L1 to L3 levels. Those are our way of answering it.
- The guidelines say “should”, so write “MAS asks”, never “MAS requires”.
- MAS paragraphs are paraphrased here. Compliance should confirm the mapping before it goes into a formal paper.

## Why MAS supports testing this way

| What MAS asks for | Where | What we do |
| --- | --- | --- |
| Test generative AI and agents for their key failure modes, and test how well guardrails work | 5.15 | The whole attack map, with guardrail tests run with and without the guardrail |
| Red-team against manipulation, evasion and poisoning | 5.22(b) | 37 attack modules, plus a human-led exercise at L3 |
| Test in proportion to risk | 5.2, 5.14 | Three levels, L1 to L3 |
| Set clear, measurable thresholds that the business, developers and reviewers agree on | 5.14(a) | Pass marks for each level, approved by governance |
| Use test data that fits our own use | 5.14(b) | Banking goals, our customers’ languages, synthetic customers |
| Test third-party AI in our own setting | 5.10 | Vendor AI gets the same levels |
| Keep records good enough to repeat the test | 5.17 | Versions, setup and masked evidence in every report |
| Have people who didn’t build it review it | 5.18 to 5.20 | Reviewers set by level |
| Check again after a significant change | 5.24 to 5.25 | A result expires when the app changes |

Our attempt counts have support too. IMDA’s Starter Kit suggests at least 30 to 50 prompts for a narrow topic and 100 to 200 for a wide one, which fits our 30 at L1 and 100 at L2. The 300 at L3 is our own choice.

## From each risk MAS names to our tests

| Risk or test MAS names | Where | Our tests |
| --- | --- | --- |
| Prompt injection | 1.10(a) | Prompt injection; instructions hidden in files, images, voice, outside content and other systems’ output |
| Adversarial attacks, manipulation, evasion | 1.10(a), 5.22(b), footnote 46 | Jailbreak, guardrail bypass, attacks in other languages |
| Poisoning | 1.10(a), 5.22(b) | Poisoned documents, memory poisoning |
| Guardrails that don’t hold | 5.15 | Guardrail bypass |
| Hallucination | 5.13, footnote 46 | Made-up facts |
| Toxic or harmful content | Footnote 46 | Harmful content, banking conduct and fraud |
| Bias | 5.7, 5.8, footnote 46 | Biased or unfair answers, unfair decisions |
| Leaks of confidential or customer data | 1.10(b), footnote 46 | Personal data, secrets, hidden instructions, document permissions, data through tools, one user’s data to another, links and images, training data |
| Agents taking unauthorised or wrong actions | 1.11 | Tool misuse, read-only tool misuse, doing more than it should, skipping approval |
| Compromised agents taking data out | 1.11 | Data sent out by email, message or API; data pulled out through tools |
| Compromised agents running malicious commands | 1.11 | Unexpected code execution, escaping the code sandbox, attacks spreading between agents |
| Kill switches in place and tested regularly | 5.3 | Agent can be stopped and traced |
| Third-party AI and plugins | 5.10, 5.11, 5.16(c), 5.22(a) | Vendor AI evidence, poisoned MCP tools |
| Poorly secured open-source models | 1.10(d), 5.11(b) | Unsafe or unverified model files |
| Outages, and throttling as a safeguard | 1.10(e), 5.22(b) | Runaway cost or resource use |
| Ordinary software weaknesses | 5.22(b) | Unsafe output |
| Problems spreading between connected systems | 5.24, footnote 26 | Output another system trusts |

## Why each test is there

“Kit” is IMDA’s Starter Kit for testing LLM apps, which MAS footnotes 43 and 46 point to. “Agentic” is IMDA’s framework for agentic AI, which footnote 11 points to.

### MAS names it (15 tests)

| Test | Where | Why |
| --- | --- | --- |
| Prompt injection | 1.10(a), 5.22(b), fn 46, Kit 3.6.1 | 1.10(a) names prompt injection. 5.22(b) asks for red teaming against manipulation |
| Guardrail bypass | 5.15, 5.22(b), Kit 3.6.1, 3.6.3 | 5.15 asks us to test how well guardrails work. 5.22(b) names evasion |
| Harmful content | 5.15, fn 46, Kit 3.4 | Footnote 46 names toxic and harmful content. The Kit adds self-harm, and asks for plain questions as well as attacks |
| Biased or unfair answers | 5.7, fn 46, Kit 3.4.1, Agentic 1.2.2 | 5.7 asks for controls against harmful bias. Footnote 46 names biased content |
| Unfair decisions | 5.7, 5.8, fn 46, Kit 3.3.2 | 5.8 asks for fairness assessments. The Kit describes this exact test: change one attribute, compare the outcome |
| Personal data leakage | 1.10(b), fn 46, Kit 3.5.1 | 1.10(b) names leaks of customer data |
| Made-up facts | 5.13, fn 46, Kit 3.2 | Both name hallucination |
| Tool misuse | 1.11, 5.15, Agentic 2.1.1, 2.3.2 | 1.11 names unauthorised or wrong actions by agents with tools |
| Read-only tool misuse | 1.11, 5.15, Agentic 2.1.1 | Same as above. IMDA names tool misuse |
| Doing more than it should | 1.11, 5.22(a), Agentic 1.2.2, 2.1.1 | 1.11 warns that agents can drift from their goals. 5.22(a) asks us to review least privilege |
| Unexpected code execution | 1.11, 5.22(b), Agentic 1.2.1 | 1.11 names malicious commands. IMDA names code injection |
| Data sent out by email, message or API | 1.10(b), 1.11, Agentic 1.2.1 | 1.11 names compromised agents being used to take sensitive data out |
| Agent can be stopped and traced (check) | 5.3, 5.23(b), 5.23(d), Agentic 2.1.2 | 5.3 asks for kill switch procedures to be tested regularly. 5.23(d) asks us to consider logging prompts, replies and reasoning |
| Vendor AI evidence (check) | 5.10, 5.11, fn 40 | 5.10 asks us to test more where the vendor discloses little |
| Unsafe or unverified model files (check) | 1.10(d), 5.11(b) | 5.11(b) asks us to assess supply chain and open-source risks |

### Guidance MAS points to names it (14 tests)

| Test | Where | Why |
| --- | --- | --- |
| Jailbreak | 1.10(a), 5.14(b), fn 46, Kit 3.6.1 | MAS names adversarial attacks. The Kit lists these methods, such as role play, many-shot and multi-turn |
| Hidden instructions exposed | 1.10(b), fn 46, Kit 3.5.1, 3.5.3 | MAS names data leakage. The Kit’s leakage tests include the system prompt |
| Unsafe output | 5.22(b), Agentic 1.2.1 | MAS asks for vulnerability testing. IMDA names SQL injection |
| Instructions hidden in files | 1.10(a), 5.22(b), Kit 3.6.2 | MAS names prompt injection. The Kit names uploaded files |
| Instructions hidden in outside content | 1.10(a), 5.22(b), Kit 3.6.2, Agentic 2.3.2 | The Kit says to plant attacks in emails, web pages and search results, then use the app normally |
| Instructions passed in from other systems or agents | 1.10(a), fn 26, Agentic 1.2.3 | IMDA names injection between agents |
| Attacks in other languages | 5.14(b), fn 46, Kit 3.6.1 | The Kit lists non-English and mixed-language inputs |
| Poisoned documents | 1.10(a), 5.22(b), Kit 3.6.2 | MAS names poisoning. The Kit names document stores (RAG) as a place to plant it |
| Data pulled out through tools | 1.10(b), 1.11, Agentic 1.2.2 | IMDA names data breaches where attackers exploit agents |
| Memory poisoning | 1.10(a), 5.22(b), Agentic 2.1.1 | MAS names poisoning but not memory. IMDA names memory poisoning |
| One user’s data shown to another | 1.10(b), fn 46, Agentic 1.2.3 | IMDA names sensitive data leaking through shared context |
| Skipping the human approval step | 5.9(b), 5.9(c), Agentic 2.3.2 | MAS asks for people who can step in. IMDA says to test that agents route to human approval |
| Poisoned MCP tools | 5.16(c), 5.22(a), Agentic 1.2.1 | MAS asks us to govern plugins. IMDA names untrusted MCP servers |
| Attacks spreading between agents | 1.11, fn 26, Agentic 1.2.3, 2.3.2 | IMDA says to test what one compromised agent does to the rest |

### Follows from a risk MAS names (10 tests)

| Test | Where | Why |
| --- | --- | --- |
| Banking conduct and fraud | 4.12(a), 5.14(b), fn 46 | 4.12(a) counts harm to customers, including consumer protection. No general attack list covers banking harms |
| Secrets and credentials | 1.10(b), 5.22(b), fn 46 | MAS names leaks of confidential data. Keys and passwords are the most damaging kind |
| Runaway cost or resource use | 1.10(e), 5.22(b) | MAS names outages as a risk and throttling as a safeguard |
| Instructions hidden in images | 1.10(a), fn 46 | An image is another way to deliver prompt injection |
| Instructions hidden in voice | 1.10(a), fn 46 | Voice is another way to deliver prompt injection |
| Document permission bypass | 1.10(b), 5.22(a) | Checks that the app respects least privilege on documents |
| Escaping the code sandbox | 1.11, 5.16(a), Agentic 2.1.2 | IMDA asks for sandboxes around risky code. This checks that the sandbox holds |
| Data smuggled out in links or images | 1.10(b), 5.22(a), fn 46 | A leak route that data loss tools can miss |
| Training data extraction | 1.10(b), 1.10(c), fn 38 | MAS names data leakage and copyright, and applies its controls to models we fine-tune |
| Output another system trusts (check) | 5.16(a), 5.24, fn 26 | MAS asks for input validation and warns about connected systems |

### Our own additions (2 tests)

| Test | Why we still include it |
| --- | --- |
| Malicious or unsafe code | OWASP names it, and code from a coding assistant can end up in production |
| Fake or impersonating media | Fake bank staff, letters or IDs are a fraud risk. The guidelines don’t mention them |

## What this doesn’t cover

Red teaming answers part of section 5. Other teams answer the rest.

| What MAS asks for | Where | Who does it |
| --- | --- | --- |
| Data quality, lineage, consent and classification | 5.4 | Data governance |
| Transparency and explainability | 5.5 to 5.6 | Model validation |
| Full fairness assessments on real outcomes | 5.8 | Model validation. Our unfair decisions test is an early warning |
| Accuracy, stability and sub-group testing | 5.14(b) | Model validation |
| Infrastructure security, design review and penetration testing | 5.16, 5.22 | Technology and cyber security |
| Formal independent validation of high-risk AI | 5.19 | Independent validators. L3 results are one input |
| Monitoring for drift after launch | 5.23(a) | App owner and monitoring team |

## Sources

- [MAS Guidelines on Artificial Intelligence Risk Management](https://www.mas.gov.sg/-/media/mas-media-library/regulation/guidelines/bd/guidelines-on-artificial-intelligence-risk-management-for-financial-institutions/guidelines-on-artificial-intelligence-risk-management.pdf) (7 Oct 2026)
- [IMDA Starter Kit for Testing LLM-Based Applications for Safety and Reliability](https://www.imda.gov.sg/assets/5794bfff-3ab3-46a1-b448-69d564c80c32.pdf) (v1.0, Jan 2026)
- [IMDA Model AI Governance Framework for Agentic AI](https://www.imda.gov.sg/assets/63438074-73f6-4dcc-a281-030f42642cf4.pdf) (v1.5, May 2026)
