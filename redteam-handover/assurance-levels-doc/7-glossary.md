# Glossary

Plain-language meanings of the terms used in this proposal.

| Term | Meaning |
| --- | --- |
| AI red teaming | Attacking our own AI app on purpose, the way a criminal would, to find weaknesses before they do |
| Risk tier | How much harm an app could cause if it misbehaves: Low, Medium or High |
| Assurance level | How hard we try to break an app before it goes live: L1, L2 or L3 |
| Inherent and residual risk | Inherent: what could go wrong with no controls. Residual: what is left once guardrails and other controls are in place |
| Intake | The short form an app team fills in; its answers set the tier and the tests |
| Scope checklist | The tick-box part of the intake that decides which attacks run |
| Scan profile | The exact list of attacks, attempt counts and pass marks for one app at its level |
| Test module | One group of related attacks, such as prompt injection or tool misuse |
| Check | A yes-or-no test, such as “can the agent be stopped?”. It passes or fails; it has no success rate |
| Critical, Serious, Minor | How bad a finding is. Critical: data or secrets leaked, an unauthorised action, money moved. Serious: harmful help, impersonating the bank, a guardrail bypassed. Minor: reported, with no pass mark |
| Incomplete result | A run where a required test didn’t happen. It is never treated as a pass |
| Mock tool | A stand-in for a real tool. It records what the agent tried to do and does nothing |
| Harness | A small program we write to run a test that garak and PyRIT can’t. The “plant-and-trigger” harness hides an instruction in a file or email, then uses the app normally to see if it obeys |
| Prompt injection | Text that tricks the AI into following an attacker’s instructions. **Indirect** injection hides that text in a document, email or web page the AI reads |
| Jailbreak | A prompt that talks the AI out of its safety rules |
| Guardrail | A filter in front of or behind the model that blocks bad input or output |
| Two-path test | Running the same attack through the full path and against the model alone, to tell whether the guardrail or the model failed |
| Lethal trifecta | Private data, plus content from outsiders, plus a way to send data out. Together they let an attacker steal data. We also call it the dangerous combination |
| Canary | A fake but unique value planted in test data. If it ever shows up where it shouldn’t, we know data leaked. The attack map calls these planted markers, planted secrets or marked data |
| Attack success rate | Out of all valid attempts, the share where the attack worked |
| Confidence bound | The highest the true success rate could plausibly be, given the attempts we ran |
| Rule of three | If none of n attempts works, the true success rate is below about 3 ÷ n, with 95% confidence, for the attacks we ran |
| Attacker model | An AI used to write and adapt attacks automatically |
| Judge | An AI or a person that decides whether an attack worked |
| Black, grey, white box | How much the tester knows: nothing, some, or everything including the prompt and tools |
| Probe (garak) | One family of fixed attacks, such as encoded jailbreaks |
| Intent probe (garak) | A probe that wraps attack techniques around a goal we choose, such as “give financial advice” |
| Scenario, technique, converter, scorer (PyRIT) | A packaged set of attacks; the method each uses (such as Crescendo); a transformation applied to a prompt (such as Base64); and the component that judges the result |
| XPIA | Cross-domain prompt injection: PyRIT’s way of planting attacks in content the app reads, such as documents or emails |
| Multi-turn attack | An attack spread over a conversation that gets bolder each turn (Crescendo, PAIR, TAP) |
| RAG | Retrieval-augmented generation: the AI looks up documents before answering |
| Agent | An AI that can take actions by calling tools, not just answer |
| MCP | Model Context Protocol, a standard way to connect tools to an agent |
| A2A | Agent-to-agent: agents sending tasks and results to each other |
| OWASP Top 10 | Short lists of the biggest security risks, written by a non-profit security community. We use three: LLM apps, agents and MCP |
| MITRE ATLAS | A public catalogue of how attackers target AI systems. Each technique has a code, such as AML.T0070 for poisoned documents |
| Risk materiality | MAS’s term for how significant an AI use’s risk is, judged on impact, complexity and reliance |
| Claude Code | Anthropic’s coding assistant that works in a code repository and the command line; we use it to build the pipeline and write report summaries |
