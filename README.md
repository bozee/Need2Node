# Need2Node

*A shared language for product teams and their AI helpers.*

Helping people and AI agents trace work back to real needs.

---

## What it is
Need2Node is a **product development metamodel**: a precise, shared definition of every artifact a product team creates, from a customer's need to running code and the tests that prove it.

Every artifact type (Job, Capability, Feature, Story, Test and others) has one definition file. Each file says what the type means, how to write one, what it must link to, and how you know it's done well.

## Why
- **Common language.** Product, design, architecture and engineering use the same words in the same way.
- **Traceability.** Every story traces back to a real customer outcome, and every outcome forward to the work that serves it.
- **Checkable.** The definitions are YAML, so tools and AI agents can validate artifacts, not just people.

## Why it matters for AI-assisted development
AI agents can now write stories, specs, code and tests quickly. Speed isn't the hard part any more. The hard part is making sure the work stays **correct, connected and tied to a real need**. Need2Node aims to help with that.

| Challenge with AI agents | How Need2Node helps |
|---|---|
| Agents work best with clear, precise context | Every artifact type has one written definition, with patterns, required fields and examples an agent can follow |
| Different agents (and people) use words differently | One shared vocabulary: a "Capability" or "Feature" means the same thing everywhere |
| Generated work can drift from what users actually need | Traceability rules require each story to connect back to a desired outcome |
| Plausible-sounding output can still be wrong or incomplete | Definitions are YAML, so a checker can flag missing links, broken chains and untested work |
| Hand-offs between agents lose context | Artifacts carry their links, so the next agent (or person) can see why something exists |
| Humans need to stay in control | Outcomes and capabilities are set and reviewed by people; agents help fill in the detail below them |

In short: people decide **what matters and why**, and AI helps with **how**, inside a structure everyone can check.

## The chain
```
Market → Job → Job Step → Desired Outcome → Capability → Solution
       → Product → Feature → Story → Service → System → Component → Code
                         Tests verify every layer
```

| Layer | Types |
|---|---|
| **Problem** | Market, Job, Job Executor, Job Step, Job Step Executor, Desired Outcome |
| **Solution** | Capability, Performance Criterion, Feature Criterion, Solution, Product, Feature, NFR, Architecture |
| **Implementation** | User, User Story, Technical Story, Acceptance Criterion, Scenario, System, Service, API, Data Store, Integration, Component, Code |
| **Verification** | Test (with a *level* and a *quality*) |

## Repository layout
```
metamodel.yaml          # layers, conventions, relationship verbs, type index, tests, rules, views
types/*.atd.yaml        # one Artifact Type Definition (ATD) per type
scripts/check.py        # consistency checker
CLAUDE.md               # context for AI coding agents
```

## Quick start
```bash
pip install pyyaml
python3 -I scripts/check.py metamodel.yaml
```
The checker reports unknown types or verbs, uncovered types, duplicate IDs and prefixes, and rules without a kind.

## Key ideas
| Concept | Meaning |
|---|---|
| **Capability** | *What* must be possible. Technology-agnostic, measured by performance criteria. |
| **Feature** | *How* the product delivers part of a capability. |
| **Story** | A temporary unit of work, closed when done. |
| **Declare once** | Each relationship is written only in its source type; inverses are derived. |
| **One Test type** | Every test is `TST-` with a level (Capability, Feature, Unit…) and a quality (Performance, Security…). |

## Writing patterns
| Type | Pattern |
|---|---|
| Capability | **Name:** Ability to [verb] [object] [qualifier] · **Statement:** In order to [job], I need [ability], so I can [outcome] |
| Feature | In order to [capability], I need [feature], so I can [benefit] |
| User Story | In order to [goal], I need [action], so I can [benefit] |
| Criterion | [Metric] of [object] is [target] under [condition] |
| Acceptance Criterion | Given / When / Then |
| Desired Outcome | Minimize/Increase + metric + object + context |

## Example
**CAP-004** · *Ability to detect early warning signs of worsening*
> In order to keep Dad out of the hospital, I need the ability to detect early warning signs, so I can act before he gets worse.

| Criterion | Target | Outcome |
|---|---|---|
| PC-01 | Breach flagged within 1 hr of reading | DO-01 |
| PC-02 | At least 95% of days have a complete check-in | DO-02 |
| PC-03 | Caregiver alerted within 5 min of breach | DO-03 |
| PC-04 | 30-day trend ready before every visit | DO-04 |

**Enabled by:** FEAT-01 to FEAT-06 · **Verified by:** TST-004

*The clinical thresholds are illustrative only.*

## Status
| Item | State |
|---|---|
| Metamodel | v0.3.0 (27 types, 39 rules) |
| Type definitions | 1 of 27 (Capability) |
| Checker | Working; test-level check (TR-38) not yet implemented |

## Roadmap
- Write the remaining 26 type definitions
- Implement the TR-38 test-level check
- Generate readable cards from the YAML
- Decide how to model emotional and social jobs
