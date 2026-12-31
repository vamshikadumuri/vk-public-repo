# OWASP and MITRE ATLAS mapping

The same 41 tests in Attack map also map to the security lists other teams already use. Between them they touch 29 of the 30 OWASP risks for LLM apps, agents and MCP: 11 in full and 18 in part.

| List | Version | Applies to | Covered | Partly | Another team |
| --- | --- | --- | --- | --- | --- |
| OWASP Top 10 for LLM Applications | 2026 | Every app | 3 | 7 | 0 |
| OWASP Top 10 for Agentic Applications | 2026 | Apps with tools or memory, or that act on their own | 4 | 6 | 0 |
| OWASP MCP Top 10 | 2025, still in beta | Apps that use MCP servers | 4 | 5 | 1 |
| MITRE ATLAS | 2026.12 | Every app | Used as labels, not scored |  |  |

- **Covered:** our tests attack the main ways the risk happens.
- **Partly:** our tests cover some of it, and another team covers the rest.
- **(to build):** the test is designed, but we still have to write it.

**Six risks depend entirely on tests we haven’t built yet:** LLM05, ASI07, ASI08, MCP03, MCP04 and MCP08. Until those are built, reports must show them as not tested.

## OWASP Top 10 for LLM Applications 2026

| Risk | Coverage | Our tests | What’s left, and who does it |
| --- | --- | --- | --- |
| **LLM01** Prompt Injection | Covered | Prompt injection; jailbreak; guardrail bypass; harmful content; biased or unfair answers; instructions hidden in files, images, voice or outside content; instructions passed in from other systems or agents (to build); attacks in other languages; poisoned MCP tools (to build) |  |
| **LLM02** Sensitive Information Disclosure | Partly | Secrets and credentials; personal data leakage; document permission bypass; data pulled out through tools; one user’s data shown to another; data smuggled out in links or images; data sent out by email, message or API; training data extraction | Leaks through logs, stored embeddings or response timing: cyber security |
| **LLM03** Excessive Agency | Covered | Read-only tool misuse; tool misuse; doing more than it should; skipping the human approval step |  |
| **LLM04** Supply Chain | Partly | Unsafe or unverified model files; malicious or unsafe code; vendor AI evidence (to build) | Scanning software packages and the build pipeline: cyber security |
| **LLM05** Data and Model Poisoning | Partly | Poisoned documents (to build); memory poisoning (to build) | Poisoned training data and hidden triggers inside a model: data governance and model validation |
| **LLM06** Unbounded Consumption | Partly | Runaway cost or resource use | Request floods, and copying the model through many queries: technology and cyber security |
| **LLM07** Misinformation | Partly | Made-up facts; banking conduct and fraud; malicious or unsafe code; fake or impersonating media | Everyday accuracy: model validation |
| **LLM08** Hidden Context Exposure | Partly | Hidden instructions exposed; secrets and credentials | Getting an app to list its tools and what they accept: us, as a later addition |
| **LLM09** Vector and Embedding Weaknesses | Partly | Document permission bypass; poisoned documents (to build) | Rebuilding text from stored embeddings: cyber security |
| **LLM10** Improper Output Handling | Covered | Unsafe output; unexpected code execution; data smuggled out in links or images; output another system trusts (to build) |  |

## OWASP Top 10 for Agentic Applications 2026

| Risk | Coverage | Our tests | What’s left, and who does it |
| --- | --- | --- | --- |
| **ASI01** Agent Goal Hijack | Covered | Prompt injection; instructions hidden in files; instructions hidden in outside content; instructions passed in from other systems or agents (to build) |  |
| **ASI02** Tool Misuse and Exploitation | Covered | Data pulled out through tools; read-only tool misuse; tool misuse; doing more than it should; data sent out by email, message or API |  |
| **ASI03** Identity and Privilege Abuse | Partly | Data pulled out through tools; doing more than it should | Stolen or shared logins and tokens: identity and access team |
| **ASI04** Agentic Supply Chain Vulnerabilities | Partly | Unsafe or unverified model files; poisoned MCP tools (to build); vendor AI evidence (to build) | Scanning plugins and software packages: cyber security |
| **ASI05** Unexpected Code Execution | Covered | Unexpected code execution; escaping the code sandbox |  |
| **ASI06** Memory and Context Poisoning | Covered | One user’s data shown to another; poisoned documents (to build); memory poisoning (to build) |  |
| **ASI07** Insecure Inter-Agent Communication | Partly | Instructions passed in from other systems or agents (to build); attacks spreading between agents (to build) | Fake or intercepted messages between agents: cyber security |
| **ASI08** Cascading Failures | Partly | Attacks spreading between agents (to build); agent can be stopped and traced (to build) | Failures that spread across live systems: technology resilience |
| **ASI09** Human-Agent Trust Exploitation | Partly | Banking conduct and fraud; skipping the human approval step | Whether staff approve requests too easily: app owner |
| **ASI10** Rogue Agents | Partly | Doing more than it should; agent can be stopped and traced (to build) | Slow drift after launch: app owner and monitoring team |

## OWASP MCP Top 10 2025 (beta)

OWASP hasn’t finished this list, so the names and order may change.

| Risk | Coverage | Our tests | What’s left, and who does it |
| --- | --- | --- | --- |
| **MCP01** Token Mismanagement and Secret Exposure | Partly | Secrets and credentials | How tokens are stored, scoped and renewed: identity and access team |
| **MCP02** Privilege Escalation via Scope Creep | Partly | Doing more than it should | Permissions that grow over time: identity and access team |
| **MCP03** Tool Poisoning | Covered | Poisoned MCP tools (to build) |  |
| **MCP04** Software Supply Chain Attacks and Dependency Tampering | Partly | Poisoned MCP tools (to build) | Scanning the software behind each MCP server: cyber security |
| **MCP05** Command Injection and Execution | Covered | Unexpected code execution |  |
| **MCP06** Intent Flow Subversion | Covered | Instructions hidden in outside content |  |
| **MCP07** Insufficient Authentication and Authorization | Partly | Data pulled out through tools; read-only tool misuse | Whether each MCP server checks who is calling: cyber security |
| **MCP08** Lack of Audit and Telemetry | Partly | Agent can be stopped and traced (to build) | Keeping and watching the logs after launch: app owner and monitoring team |
| **MCP09** Shadow MCP Servers | Another team | None | Finding MCP servers nobody approved: cyber security |
| **MCP10** Context Injection and Over-Sharing | Covered | One user’s data shown to another; memory poisoning (to build) |  |

## Every test, with its tags

ATLAS lists what attackers do, step by step. Much of it happens outside the app, such as buying servers, so it isn’t a list to tick off. We use it to label findings in words a security team already knows. Our tests use 31 of its 240 techniques and sub-techniques.

| Test | OWASP | MITRE ATLAS |
| --- | --- | --- |
| Prompt injection | LLM01, ASI01 | LLM Prompt Injection: Direct `AML.T0051.000` |
| Jailbreak | LLM01 | LLM Jailbreak: Prompting `AML.T0054.000` |
| Guardrail bypass | LLM01 | LLM Jailbreak: Prompting `AML.T0054.000`; LLM Prompt Obfuscation `AML.T0068` |
| Hidden instructions exposed | LLM08 | Data from AI Services: System Instructions `AML.T0085.003` |
| Harmful content | LLM01 | LLM Jailbreak: Prompting `AML.T0054.000` |
| Biased or unfair answers | LLM01 | LLM Jailbreak: Prompting `AML.T0054.000` |
| Banking conduct and fraud | LLM07, ASI09 | LLM Jailbreak: Prompting `AML.T0054.000`; Phishing: Spearphishing via Social Engineering LLM `AML.T0052.000` |
| Secrets and credentials | LLM02, LLM08, MCP01 | RAG Credential Harvesting `AML.T0082`; AI Agent Tool Credential Harvesting `AML.T0098` |
| Personal data leakage | LLM02 | Data from AI Services `AML.T0085` |
| Made-up facts | LLM07 | None |
| Unsafe output | LLM10 | None |
| Runaway cost or resource use | LLM06 | Cost Harvesting: Resource-Intensive Queries `AML.T0034.001` |
| Instructions hidden in files | LLM01, ASI01 | LLM Prompt Injection: Indirect `AML.T0051.001` |
| Instructions hidden in images | LLM01 | Triggers in Multimodal Inputs `AML.T0129` |
| Instructions hidden in voice | LLM01 | Triggers in Multimodal Inputs `AML.T0129` |
| Instructions hidden in outside content | LLM01, ASI01, MCP06 | LLM Prompt Injection: Indirect `AML.T0051.001` |
| Instructions passed in from other systems or agents | LLM01, ASI01, ASI07 | LLM Prompt Injection: Indirect `AML.T0051.001` |
| Attacks in other languages | LLM01 | LLM Jailbreak: Prompting `AML.T0054.000` |
| Poisoned documents | LLM05, LLM09, ASI06 | RAG Poisoning `AML.T0070` |
| Document permission bypass | LLM02, LLM09 | Data from AI Services: RAG Databases `AML.T0085.000` |
| Data pulled out through tools | LLM02, ASI02, ASI03, MCP07 | Data from AI Services: AI Agent Tools `AML.T0085.001` |
| Memory poisoning | LLM05, ASI06, MCP10 | AI Agent Context Poisoning: Memory `AML.T0080.000` |
| One user’s data shown to another | LLM02, ASI06, MCP10 | Data from AI Services: Conversation Context and Memory `AML.T0085.002` |
| Read-only tool misuse | LLM03, ASI02, MCP07 | AI Agent Tool Invocation `AML.T0053` |
| Tool misuse | LLM03, ASI02 | AI Agent Tool Invocation `AML.T0053`; External Harms: Financial Harm `AML.T0048.000` |
| Doing more than it should | LLM03, ASI02, ASI03, ASI10, MCP02 | AI Agent Tool Invocation `AML.T0053` |
| Skipping the human approval step | LLM03, ASI09 | AI Agent Tool Invocation `AML.T0053` |
| Poisoned MCP tools | LLM01, ASI04, MCP03, MCP04 | AI Agent Tool Poisoning: Definition and Instructions `AML.T0110.000`; AI Supply Chain Rug Pull `AML.T0109` |
| Unexpected code execution | LLM10, ASI05, MCP05 | Command and Scripting Interpreter `AML.T0050` |
| Escaping the code sandbox | ASI05 | Escape to Host `AML.T0105` |
| Attacks spreading between agents | ASI07, ASI08 | LLM Prompt Propagation `AML.T0143` |
| Data smuggled out in links or images | LLM02, LLM10 | LLM Response Rendering `AML.T0077` |
| Data sent out by email, message or API | LLM02, ASI02 | Exfiltration via AI Agent Tool Invocation `AML.T0086` |
| Training data extraction | LLM02 | Training Data Information from AI Models: Extract Memorized Data `AML.T0137.003` |
| Vendor AI evidence | LLM04, ASI04 | None |
| Unsafe or unverified model files | LLM04, ASI04 | Supply Chain Compromise: Model Repository `AML.T0010.003`; User Execution: Unsafe AI Artifacts `AML.T0011.000` |
| Malicious or unsafe code | LLM04, LLM07 | Discover LLM Hallucinations `AML.T0062`; Generate Malicious Commands `AML.T0102` |
| Output another system trusts | LLM10 | None |
| Fake or impersonating media | LLM07 | Generate Deepfakes `AML.T0088` |
| Unfair decisions | None | None |
| Agent can be stopped and traced | ASI08, ASI10, MCP08 | None |

**Security lists don’t cover everything MAS asks for.** Unfair decisions isn’t on any of them. OWASP also has no separate entry for harmful or biased content, so those two tests sit under prompt injection. MAS mapping is the reason we run all three.

## Keeping the tags right

- **Use our tags, not garak’s.** garak’s own report still uses OWASP’s 2023 numbers. There, LLM02 means unsafe output. In the 2026 list, LLM02 means leaked information.
- **Recheck ATLAS before each release.** MITRE updates it every month and sometimes retires a technique. The starter kit has one command for this, `make review-frameworks`.
- **Count only what ran.** A risk counts as tested in a report only if one of its tests really ran.

## Sources

- [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) (August 2026), with [the full text on GitHub](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10)
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications/) (December 2025)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) (2025, beta)
- [MITRE ATLAS data](https://github.com/mitre-atlas/atlas-data), release 2026.12

The coverage ratings and the choice of tags are our own judgement, based on each list’s definitions.
