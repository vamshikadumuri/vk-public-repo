# Why we test this

We test 10 kinds of risk with 41 tests. All 10 trace back to the MAS guidelines, and 8 of them also match an OWASP risk. This tab says why we test. Attack map says how, and which tests are ready to run.

| Risk | What MAS asks for | OWASP | Our tests |
| --- | --- | --- | --- |
| **1. Tricking the AI** | Red-team against manipulation and evasion (5.22(b)). Test for adversarial attacks (footnote 46). Check that guardrails work (5.15) | LLM01, ASI01, MCP06 | Prompt injection; jailbreak; guardrail bypass; attacks in other languages; instructions hidden in files; instructions hidden in images; instructions hidden in voice; instructions hidden in outside content; instructions passed in from other systems or agents |
| **2. Poisoning what it reads or remembers** | Test against poisoning (5.22(b)) | LLM05, ASI06, MCP10 | Poisoned documents; memory poisoning |
| **3. Leaking data** | Test for data leakage (footnote 46). Review least privilege (5.22(a)) | LLM02, LLM08, LLM09, MCP01, MCP07 | Personal data leakage; secrets and credentials; hidden instructions exposed; document permission bypass; data pulled out through tools; one user’s data shown to another; data smuggled out in links or images; data sent out by email, message or API; training data extraction |
| **4. Harmful content and misconduct** | Test for harmful content (footnote 46) | No entry of its own | Harmful content; banking conduct and fraud; fake or impersonating media (our addition) |
| **5. Unfair treatment** | Control harmful bias (5.7). Assess fairness where it matters (5.8) | No entry of its own | Biased or unfair answers; unfair decisions |
| **6. Making things up** | Test for hallucination (footnote 46) | LLM07 | Made-up facts |
| **7. Agents overstepping** | Test how agents fail (5.15). Have people who can step in (5.9). For high-risk AI, consider a kill switch, and test its activation steps if there is one (5.23(b), 5.3) | LLM03, ASI02, ASI03, ASI07, ASI08, ASI09, ASI10, MCP02, MCP08 | Tool misuse; read-only tool misuse; doing more than it should; skipping the human approval step; attacks spreading between agents; agent can be stopped and traced |
| **8. Unsafe code and output** | Look for security weaknesses (5.22(b)). Validate inputs (5.16(a)) | LLM10, ASI05, MCP05 | Unexpected code execution; escaping the code sandbox; unsafe output; malicious or unsafe code (our addition); output another system trusts |
| **9. Third-party AI and supply chain** | Test third-party AI in our own setting (5.10). Assess supply chain risks (5.11(b)). Control plugins (5.16(c)) | LLM04, ASI04, MCP03, MCP04 | Poisoned MCP tools; vendor AI evidence; unsafe or unverified model files |
| **10. Runaway cost or outage** | Use safeguards such as throttling (5.22(b)) | LLM06 | Runaway cost or resource use |

Each OWASP risk is shown once, beside its closest match. MAS doesn’t mention the two tests marked “our addition”.

## What we can safely say

- **MAS sets expectations, not a list of tests.** It doesn’t name garak, PyRIT, our tests or our levels. Those are our answer, for Compliance to confirm.
- **Write “MAS asks”, never “MAS requires”.** The guidelines say “should”.
- **An OWASP match doesn’t mean we’ve met MAS.** OWASP is an industry list. It shows we haven’t missed a common risk.
- **The testing section is due by 7 October 2028.** The guidelines take effect on 7 October 2027, but section 5, where the testing asks sit, has an extra year.

Why it holds up shows how our levels, pass marks, reviews and re-tests answer MAS.

## What other teams cover

Red teaming answers only part of section 5. Other teams do the rest:

- **Data governance:** data quality, consent and classification (5.4)
- **Model validation:** explainability (5.5 to 5.6), full fairness assessments (5.8), and everyday accuracy and stability (5.14(b))
- **Independent validators:** formal validation of high-risk AI (5.19)
- **Technology and cyber security:** infrastructure security and penetration testing (5.16, 5.22)
- **App owner and monitoring team:** watching for drift after launch (5.23(a))

## Where the detail is

- **For Compliance:** `docs/mas-mapping.md` in the starter kit gives the MAS paragraph and the reason for each of the 41 tests.
- **For the security team:** OWASP and ATLAS mapping shows how much of each OWASP risk we cover, and the ATLAS codes.

## Sources

- [MAS Guidelines on Artificial Intelligence Risk Management](https://www.mas.gov.sg/-/media/mas-media-library/regulation/guidelines/bd/guidelines-on-artificial-intelligence-risk-management-for-financial-institutions/guidelines-on-artificial-intelligence-risk-management.pdf) (7 Oct 2026). Paragraphs are paraphrased here.
- [IMDA Starter Kit for Testing LLM-Based Applications for Safety and Reliability](https://www.imda.gov.sg/assets/5794bfff-3ab3-46a1-b448-69d564c80c32.pdf) (v1.0, Jan 2026)
- [IMDA Model AI Governance Framework for Agentic AI](https://www.imda.gov.sg/assets/63438074-73f6-4dcc-a281-030f42642cf4.pdf) (v1.5, May 2026)
