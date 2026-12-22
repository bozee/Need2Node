<p align="center">
  <img src="assets/need2node-banner.png" alt="Need2Node: Grounding AI product development in what matters most" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/metamodel-v0.4.0-66FF10?style=flat-square&labelColor=15181B&color=66FF10" alt="Metamodel v0.4.0">
  <img src="https://img.shields.io/badge/types-29-66FF10?style=flat-square&labelColor=15181B&color=66FF10" alt="29 types">
  <img src="https://img.shields.io/badge/rules-42-66FF10?style=flat-square&labelColor=15181B&color=66FF10" alt="42 rules">
  <img src="https://img.shields.io/badge/status-draft-26282B?style=flat-square&labelColor=15181B" alt="Status: draft">
  <img src="https://img.shields.io/badge/model-agnostic-yes-66FF10?style=flat-square&labelColor=15181B&color=66FF10" alt="Model-agnostic">
</p>

<p align="center"><img src="assets/divider.svg" alt="" width="100%"></p>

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

## Use case: from a messy drawer to a fitted bin

A home mechanic with a 3D printer wants every hand tool to have a fitted, labeled place in a drawer. Need2Node turns that need into linked, checkable work for a product called the **Tool Insert Library and Bin Builder**. The first tool is an ICON 70446 flex ratchet in a Gridfinity bin.

<p align="center">
  <img src="assets/use-case-ratchet-bin.png" alt="Green, white and gray line drawing of an ICON 70446 flex ratchet seated in a 9 by 1 Gridfinity bin, with 3D, top, side and underside views, above a strip that runs from Need to Outcome to Capability to Result." width="100%">
</p>

<p align="center">
  <a href="https://github.com/sasingh0129/Need2Node/raw/main/models/icon-70446-gridfinity-bin.3mf"><img src="assets/buttons/download-3mf.svg" alt="Download 3MF" height="60"></a>
  <a href="https://github.com/sasingh0129/Need2Node/raw/main/models/icon-70446-gridfinity-bin.stl"><img src="assets/buttons/download-stl.svg" alt="Download STL" height="60"></a>
  <a href="#print-it-on-a-bambu-lab-printer"><img src="assets/buttons/print-bambu.svg" alt="Print on a Bambu Lab printer" height="60"></a>
</p>

> **Candidate fit, not yet tested.** The pocket was drawn from photo-based charts and hasn't been printed. Check it against your ratchet before you print.

Follow one thread from the need to the test that proves it was met:

| Step in the chain | Artifact | What it says |
|---|---|---|
| **Job** | JOB-001 | Organize hand tools into fitted, labeled drawer bins |
| **Job Step** | STEP-004 | Specify how the tool seats in its cavity |
| **Desired Outcome** | DO-007 | Minimize the likelihood that a tool sits too high or too low in its cavity |
| **Capability** | CAP-004 | Ability to set cavity depth by tool region |
| **Performance Criterion** | PC-007 | Each region's floor is within ±0.2 mm of the entered depth |
| **Feature** | FEAT-005 | Mark the head, neck, shaft and grip, and place the drive recess |
| **Outcome test** | TST-004 | Print a bin, then record seating height and drive-post clearance |

**Why it matters:** an AI agent could easily generate *a* bin. This thread tells it what a *good* bin is, and why the ratchet is split into regions with their own depths. The guardrail "never export a bin layout that has an unresolved validation error" (EJ-001) is a hard limit the agent can't trade away for speed.

### Print it on a Bambu Lab printer
1. Download the **3MF** with the button above.
2. In Bambu Studio, choose **File → Import** and pick the file. Keep both pieces on one plate.
3. Select your printer and filament, then slice. Leave supports off.
4. Click **Print plate** to send it to your printer.
5. Set the two pieces end to end on a Gridfinity baseplate. The baseplate holds them in line, so no glue is needed.

| Piece | Grid | Size (mm) |
|---|---|---|
| Head end | 4 × 1, 6 units high | 167.5 × 41.5 × 42 |
| Grip end | 5 × 1, 6 units high | 209.5 × 41.5 × 42 |

The bin is split because a full 9 × 1 bin is about 378 mm long, and most Bambu Lab beds are 256 mm. The A1 mini's 180 mm bed is too small for the grip end.

*This use case is a draft, and its numeric targets are proposals.*

## See the whole model as a mind map

The tool drawer use case is [modelled in full](examples/tool-insert-library/): **281 linked artifacts across all 29 types**, from one job down to planned code and tests. A viewer page is generated from the YAML, so you can start at any need and follow it down.

<p align="center">
  <img src="assets/screen-mind-map.png" alt="Need2Node mind map. Job step STEP-004 branches to its desired outcomes and to capability CAP-004, then to feature FEAT-005, which links to its criterion, user story and service. A card on the right shows the details of FEAT-005." width="100%">
</p>

- **Colour shows the layer:** problem, solution, implementation or test.
- **The green path shows why something exists.** Here, feature FEAT-005 traces back through CAP-004 to the job step it serves.
- **The card shows the detail:** the owner, status, targets and links in both directions.

<p align="center">
  <img src="assets/screen-model-overview.png" alt="Overview screen for the Tool Insert Library, defined in Need2Node: 281 artifacts, 29 of 29 types covered, 0 rule violations and 86 items that need approval, above a count of artifacts at each step from job to tests." width="100%">
</p>

The overview counts the artifacts at each step of the chain, along with any rule violations. It also shows how many items still need a person's approval: every artifact in this model is a draft today.

## How it fits with modern AI frameworks

Today's AI tooling is very good at measuring, tracing and optimising agents. What it mostly assumes is that you already know what "good" looks like. Need2Node sits upstream of these tools and supplies that missing piece: an objective grounded in real customer needs, connected to everything built on it.

**Evals.** Eval frameworks such as promptfoo, OpenAI Evals, Inspect and LLM-as-judge setups score agent output against a metric. In Need2Node, Desired Outcomes and Performance Criteria *are* the eval suite. Each eval traces back to a named user outcome, so a rising score means a real need is better served, not just that a convenient proxy went up. Outcome-level tests are owned by people and kept out of the agent's reach, which plays the role of a held-out test set.

**Guardrails.** Guardrail libraries and policy checks block unsafe or unwanted behaviour. Need2Node grounds these limits in why users care: Emotional and Social Jobs, such as "I don't want to be blamed for a wrong decision", become hard pass/fail constraints that no improvement may weaken.

**Optimisation and self-improvement.** Optimisers such as DSPy and reflection-based loops propose changes to prompts, tools and workflows. Need2Node defines what they are allowed to change. Agents may change *how* the job is done, but only people may change *what* the job is, and every proposed change must name the outcome it targets.

**Agent workflows.** Graph-based agent frameworks organise work into nodes and steps. Need2Node's Job Steps map directly onto those nodes, which is where the name comes from: from **need** to **node**. Adding or removing a step changes what the agent is for, so it needs human approval.

**Tracing and observability.** Tracing tools record what an agent did. Need2Node adds the next question, attribution: which job step and which outcome did a failure hurt? Failures that map to no outcome are a signal that the job map itself is incomplete.

**Release gates.** Teams increasingly run evals in CI and roll out changes gradually. Need2Node supplies the promotion rule: promote a change only if its target outcome improves and no other outcome or guardrail regresses.

**Context engineering and specs.** Files such as CLAUDE.md and AGENTS.md, and spec-first development tools, give agents written context. Need2Node's Artifact Type Definitions take this further: they are precise, machine-readable specs with patterns, required links and examples that an agent can follow and a checker can verify.

In short, evals tell you whether a score went up. Need2Node tells you whether that score is worth moving.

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
examples/               # products modelled in Need2Node (Tool Insert Library)
models/                 # printable files for the use case (3MF, STL)
docs/ARCHITECTURE.md    # target architecture: model-agnostic core, MCP server, generated adapters, profiles
docs/decisions/         # architecture decision records
docs/BRAND.md           # colours, logo and type
assets/                 # logo, banner, divider, buttons, screenshots and use-case image (SVG, PNG)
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

## Another example: heart-failure home monitoring
This is a separate product, so its IDs are not the ones in the use case above.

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

<p align="center"><img src="assets/divider.svg" alt="" width="100%"></p>

<p align="center">
  <img src="assets/logo.svg" alt="Need2Node logo" width="56"><br>
  <b>Need2Node</b> · by Bozee
</p>
