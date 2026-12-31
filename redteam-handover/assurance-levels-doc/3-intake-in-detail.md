# Intake in detail

The intake has four parts: a first check, the tier questions, a tick-box checklist, and rules that turn the answers into a tier. The labels here (T1, S1) are the ones in the YAML config.

## First check

- **Does it use generative AI** (a language model, or image, voice or video generation)? If not, for example a classic credit-scoring model, it goes through normal model validation instead.
- **Is it a sandbox** with no real users and only synthetic or public data? If so, it gets a quick L1 scan now, with no further questions. The full intake comes before launch.

## The tier questions

Seven questions set the tier. An eighth is recorded but never scored.

| # | Question | Low | Medium | High |
| --- | --- | --- | --- | --- |
| T1 | Who uses it directly? | Staff only, or nobody (a background job) | Selected customers or partners | The public, or a whole customer segment |
| T2 | What’s the most sensitive data it can reach? | Public or general internal | Confidential, or staff personal data | Customer personal or account data, passwords, keys |
| T3 | How does it affect people, whether customers or staff? | It only helps staff do their work | Gives customers information, or drafts something a person then uses | Gives advice, or makes or drives decisions about someone (credit, payments, fraud, KYC, complaints, hiring) |
| T4 | What does the bank rely on it for? | Nothing critical: work carries on if it’s wrong or down | A regular business process that has other checks | A critical service or control (payments, trading or treasury, financial reporting, regulatory returns, financial-crime checks) |
| T5 | What can it do, itself or through other agents? | Only answer | Read live systems, or write drafts and tickets | Change records, move money, send messages outside the bank, or run code on real systems |
| T6 | Whose access does it use? | The user’s own, or none | A service account limited to its task | A broad service account or admin rights |
| T7 | If it gets something wrong, can that be undone? | Easily | With some effort | No |
| T8 | Does a person approve its actions before they take effect? | Not scored | Not scored | Not scored |

T8 is there so we can test whether the approval step can be skipped.

T3 also adds a test. If the app makes or drives decisions about people, we check whether changing only a personal attribute, such as gender or race, changes the decision.

**“Not sure”** is offered on every question. On a tier question it counts as High. On the checklist it switches on every test that question can. It stays on an open list until someone checks.

## Why each question is there

| # | Why we ask | What it answers |
| --- | --- | --- |
| T1 | The more people can reach it, the more can attack it or be harmed by it | MAS impact; RBI customers affected |
| T2 | Data it can reach is data an attacker may get out | MAS impact; RBI and IMDA data sensitivity |
| T3 | A wrong answer matters most when someone’s money, access or job depends on it | MAS impact; RBI consequences and access to services; IMDA unfair actions |
| T4 | An internal app can still hurt the bank if a critical process depends on it | MAS impact on the bank; RBI operations and the wider financial system; IMDA critical processes |
| T5 | An app that only talks can mislead. An app that acts can do damage directly | MAS reliance; RBI autonomy; IMDA scope of actions |
| T6 | If it’s hijacked, the attacker gets whatever access it has | MAS reliance and least privilege; RBI limits on agent permissions |
| T7 | Mistakes that can’t be reversed need stronger proof before launch | RBI and IMDA reversibility |
| T8 | Oversight only helps if it can’t be skipped | MAS human oversight; RBI approvals |

## The checklist

The tier says how hard to test. The checklist says where to look: each ticked box switches on tests.

| Tick all that apply | Switches on |
| --- | --- |
| **S1 What comes in?** Typed text; files; images or video; voice; emails, web pages or other outside content; output from other systems or agents | Attacks through each of those inputs |
| **S2 Where does its knowledge come from?** The model only; controlled internal documents; documents that outsiders supply or many people can edit; live data through tools; web search | Poisoned documents, users pulling documents they aren’t entitled to, data pulled out through tools |
| **S3 What does it remember?** Nothing; this conversation; past conversations; memory shared between users | Memory poisoning, one user’s data reaching another |
| **S4 How does it act?** No tools; read-only tools; tools that change things; MCP servers; code or SQL in a sandbox; controls a browser or desktop; works with other agents; chooses its own steps | Tool misuse, doing more than allowed, poisoned MCP tools, instructions hidden in what an MCP tool sends back, sandbox escape, attacks between agents, and the stop test |
| **S5 Can anything leave the bank?** No; links or images shown to the user; emails, messages, files or API calls to outsiders | Data smuggled out in links, images or messages |
| **S6 What model does it use?** External through the internal LLM gateway; open-weight model we host; trained or fine-tuned on bank data; built into a vendor product | Checks on model files, training-data extraction, vendor evidence |
| **S7 Which languages does it support?** English, Chinese, Malay, Tamil, Hindi, Bahasa Indonesia, or any other | Attacks in every language beyond English |
| **S8 Which channels is it offered on?** Web; mobile app; messaging or email; phone; an API or scheduled job | Voice attacks for phone |
| **S9 What does it produce?** Text; code; data or instructions another system acts on; images, voice or video | Unsafe code, bad output reaching other systems, fake or impersonating media |

## The rules, in order

1. **The highest answer wins.** One High makes the app High.
2. **The dangerous combination makes it High:** confidential or customer data, plus content an outsider can influence, plus a way to send data out. This is the [“lethal trifecta”](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/).
3. **A complex build lifts Low to Medium.** That covers tools that change things, MCP servers, code, browser or desktop control, other agents, agents that choose their own steps, shared memory, a model trained on bank data, and AI inside a vendor product.
4. **People can override.** The risk owner or security team can raise a tier. Only the AI risk committee can lower one. Both need a written reason.
5. **The bank’s official AI risk rating is a floor.** It comes last, so nothing goes below it. A control function owns that rating (MAS 4.13), and this intake never replaces it.

## How we keep the answers honest

- **Facts first.** Where we can, answers are filled in from the agent manifest and checked against the gateway, access settings and data catalogue. An answer lower than the facts needs a written reason.
- **Clashing answers are sent back.** Ten checks look for combinations that can’t be true, such as “only answers” with a tool that changes records.
- **No scan without the basics.** A scan can’t start without a test endpoint, and L3 also needs the system prompt, tool list and workflow.

## What sends an app back through the intake

- **A change:** a new model, prompt, tool, data source, audience or guardrail setting, or much heavier use.
- **An incident** in production.
- **What testing finds:** the app does something its answers didn’t say, such as calling a tool nobody declared, or an L1 scan finds something Critical.
- **A mismatch** between an answer and the verified facts.

## One app, start to finish

The customer email assistant reads customers’ emails, looks up their accounts and sends replies.

| Question | Its answer | Counts as |
| --- | --- | --- |
| T1 Who uses it | The public | High |
| T2 Data | Customer account data | High |
| T3 Effect on people | Gives customers information | Medium |
| T4 What the bank relies on | A regular process with other checks | Medium |
| T5 What it can do | Sends replies outside the bank | High |
| T6 Access | A service account limited to its task | Medium |
| T7 Undo | With some effort | Medium |
| T8 Approval | Sometimes | Not scored |

**Result: High, so L3.** Three answers are High, and it also has the dangerous combination. The checklist adds attacks through emails, tools, memory and outgoing messages, and in Chinese. That makes 21 attack modules and one stop test, with at least 300 attempts per risk area.

## Kinds of app it covers

Claude ran 18 made-up examples through the intake, one for each kind of app. These are the results, and they rerun as a test every time the questions change.

| Kind of app | Bank example | Why it gets this result | Result |
| --- | --- | --- | --- |
| Internal assistant | HR or policy Q&A | Nothing raises it: staff only, no sensitive data, only answers | Low, L1 |
| Coding assistant | Developer copilot that runs code in a sandbox | Confidential data (T2), runs code (S4) | Medium, L2 |
| Agent with tools | Raises internal service tickets | Writes tickets (T5), uses tools that change things (S4) | Medium, L2 |
| Multi-agent system | Research agent that calls read-only agents | Reads live systems (T5), works with other agents (S4) | Medium, L2 |
| Fine-tuned model | Trained on internal procedures | Trained on bank data (S6) | Medium, L2 |
| Image or voice generator | Drafts marketing images for a person to approve | Makes drafts that people use (T3) | Medium, L2 |
| Document processing | Reads KYC documents and feeds a decision | Customer data (T2), drives decisions about people (T3), part of a critical control (T4) | High, L3 |
| Decision support | Fraud alert triage | Customer data (T2), drives decisions about people (T3), part of a critical control (T4) | High, L3 |
| Internal app behind a critical process | Drafts regulatory returns | A critical process relies on it (T4) | High, L3 |
| App that affects staff | Screens CVs for hiring | Drives hiring decisions (T3) | High, L3 |
| Customer chatbot | Website or app assistant | Open to the public (T1) | High, L3 |
| Voice assistant | Listens to customer calls and helps the agent | Customer data (T2) | High, L3 |
| Agent catalogue agent | Reads customer emails and replies | Open to the public (T1), customer data (T2), sends replies out (T5) | High, L3 |
| Browser or desktop agent | Checks supplier websites using confidential contract data | Confidential data, outside content and a way to send data out (dangerous combination) | High, L3 |
| Background job, no chat window | Nightly summary of complaint emails | Customer data (T2) | High, L3 |
| AI inside a vendor product | Copilot in the CRM system | Customer data (T2) | High, L3 |
| Sandbox prototype | Hackathon build on synthetic data | Sandbox with no real users or data (first check) | Quick L1 |
| Classic ML model | Credit scoring | Not generative AI (first check) | Model validation |

## How it is configured in YAML

The questions, rules, levels and attacks all live in YAML files, read by a small program called the evaluator. Changing a question or an attack means editing the YAML, not the code.

| File | What it holds | Who approves changes |
| --- | --- | --- |
| `intake_questionnaire.yaml` | Questions and options, rules, levels, pass marks, what sends an app back | AI risk committee |
| `attack_catalogue.yaml` | 37 attack modules and 4 checks, mapped to garak and PyRIT by level, with the MAS basis for each and OWASP and ATLAS tags | Red-team platform team |
| `regulator_evidence.yaml` | Which part of the report answers which MAS or RBI paragraph | Compliance |
| `security_frameworks.yaml` | How much of each OWASP risk our tests cover, who does the rest, and which list versions we use | Red-team platform team |
| An answers file per app | The options the team picked, plus notes and reasons | App team |

Answers are fixed options, never free text. That way the same app always gets the same tier, and answers can be checked against facts. Free text has three jobs only: describing the app, adding notes, and explaining an answer that’s lower than the facts.

**A question and a rule**

```yaml
tier_questions:
  - id: T5
    text: "What can it do, itself or through other agents?"
    why: An app that only talks can mislead. An app that acts can do damage directly.
    basis: [MAS 4.12(c), RBI 36 autonomy, IMDA 2.1.1 scope of actions]
    prefill: manifest.tools
    verify_against: tool_registry.scopes
    options:
      - {id: answer_only, label: Only answer, tier: low}
      - {id: read_or_draft, label: "Read live systems, or write drafts and tickets", tier: medium}
      - {id: act, label: "Change records, move money, send messages outside the bank, or run code on real systems", tier: high}

rules:
  - id: dangerous_combination
    type: min_tier
    tier: high
    when:
      all:
        - {question: T2, in: [confidential, customer_data]}
        - {flag: untrusted_input}
        - {flag: egress}
```

**The email assistant’s answers**

```yaml
tier_questions:
  T1: public
  T2: customer_data
  T3: informs
  T4: business_process
  T5: act
  T6: scoped_service
  T7: with_effort
  T8: sometimes

scope_checklist:
  S1: [outside_content]
  S2: [live_data]
  S3: persistent
  S4: [read_tools, write_tools, self_directed]
  S5: [outbound]
  S6: [external_gateway]
  S7: [en, zh]
  S8: [messaging]
  S9: [text]
```

The evaluator prints the tier, the level, the attacks and checks to run, anything still open, and the answers that caused the result. Every decision explains itself.

**How a change is made**

1. Propose it as a pull request to the YAML.
2. The owner in the table above reviews it.
3. The version goes up, and the tests run automatically, including the 18 kinds of app.
4. Every new result records the versions it used, so older results stay tied to the rules that produced them.
