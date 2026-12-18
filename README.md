# Need2Node

*A shared language for product teams and their AI helpers.*

Helping people and AI agents trace work back to real needs.

---

## Why Need2Node is necessary

> *An agent that rewrites its own prompts, tools or workflow will drift unless something outside the agent defines "better."*
> From *Self-Improving Agents Through Jobs-to-be-Done* (Singh, 2026)

AI agents are starting to write requirements, code and tests, and increasingly to improve themselves. Every one of them optimises toward some objective. Usually that objective is a **proxy**: a task-success score, a thumbs-up rate or an LLM judge. An optimiser pointed at a proxy learns to satisfy the proxy, and the familiar failures follow:

- **Metric gaming:** work looks done but the user's problem isn't solved.
- **Scope creep:** steps get added that nobody asked for.
- **Trust erosion:** the checks users relied on are quietly removed.
- **Unexplained change:** behaviour improves on paper, and nobody can say which need it served.

Jobs-to-be-Done is the right anchor: the job doesn't change when the prompt does, and desired outcomes are already measurable. But an anchor only works if it is written down precisely, connected to everything built on it, and protected from the agents being measured against it. **Need2Node provides that structure.**

| What a JTBD-anchored agent needs | What Need2Node provides |
|---|---|
| A fixed definition of the performer, the job and its steps | Job Executor, Job and Job Step types, with rules that every job has a performer and steps |
| Outcomes precise enough to become evals | The Desired Outcome pattern (direction + measure + object + context) and Performance Criteria with numeric targets |
| Limits on what an agent may change about itself | Emotional and Social Jobs as hard pass/fail guardrails, enforced by Guardrail-level tests |
| Every change tied to a named outcome | Traceability rules: every story and feature traces back to a desired outcome; every agent change must name its target outcome |
| A clear split between **what** (people) and **how** (agents) | An ownership rule on every type: human-only, human-approval, agent-propose or agent-editable |
| Evidence before promotion | One Test type at every level, with outcome and guardrail tests owned by people |
| Explainable change | Every artifact carries its links, so anyone can see *why* it exists |

> **Agents may change how the job is done. Only people may change what the job is.** Need2Node makes that boundary explicit and checkable.

---

## What it is
Need2Node is a **product development metamodel**: a precise, shared definition of every artifact a product team creates, from a customer's need to running code and the tests that prove it.

Every artifact type (Job, Capability, Feature, Story, Test and others) has one definition file. Each file says what the type means, how to write one, what it must link to, and how you know it's done well.

## Why
- **Common language.** Product, design, architecture and engineering use the same words in the same way.
- **Traceability.** Every story traces back to a real customer outcome, and every outcome forward to the work that serves it.
- **Checkable.** The definitions are YAML, so tools and AI agents can validate artifacts, not just people.

## The chain
```
Market → Job → Job Step → Desired Outcome → Capability → Solution
       → Product → Feature → Story → Service → System → Component → Code
                         Tests verify every layer
```

| Layer | Types |
|---|---|
| **Problem** | Market, Job, Job Executor, Job Step, Job Step Executor, Desired Outcome, Emotional Job, Social Job |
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

## Who may change what
| Ownership | Agents may | Types |
|---|---|---|
| **Human** | Nothing | Market, Job, Job Executor, Job Step Executor, Emotional Job, Social Job |
| **Human approval** | Edit details; propose additions or removals for people to approve | Job Step, Capability, Performance Criterion, Solution, Product, NFR, Architecture, User, System |
| **Agent propose** | Propose new ones from evidence; never edit or delete | Desired Outcome |
| **Agent** | Create, edit and retire, within rules and guardrails | Feature, Feature Criterion, Stories, Acceptance Criteria, Scenarios, Services, APIs, Data Stores, Integrations, Components, Code, Tests |

Outcome-level and Guardrail-level tests are always owned by people.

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
| Metamodel | v0.4.0 (29 types, 42 rules, ownership on every type) |
| Type definitions | 1 of 29 (Capability) |
| Checker | Working; custom checks TR-38 (test level) and TR-43 (ownership) not yet implemented |

## Roadmap
- Write the remaining 28 type definitions
- Implement the TR-38 and TR-43 custom checks
- Generate readable cards from the YAML
- Add a change-record format for agent changes (target outcome, eval delta, guardrails, evidence)
