# Need2Node Architecture

*Status: draft v0.1 · December 2026 · Applies to metamodel v0.4.0*

## 1. Goals

Need2Node must be usable by any team, any AI model and any agent harness. The architecture is designed around five goals:

1. **Model-agnostic core.** The definitions never mention a specific model, vendor or tool.
2. **One source of truth.** Everything else (docs, prompts, rules files, schemas) is generated from the core.
3. **Light by default, strict when needed.** A team can start with one small file. Regulated teams switch on stricter rules through profiles.
4. **People own the what, agents own the how.** Ownership rules are part of the core, not left to each harness.
5. **Cheap, disposable adapters.** Supporting a new model or harness means writing a thin adapter, not changing the core.

## 2. Layers

```mermaid
flowchart TB
    subgraph Core["1 · Core (model-agnostic)"]
        MM[metamodel.yaml]
        ATD[types/*.atd.yaml]
        PR[profiles/*.profile.yaml]
        JS[schema/*.json - generated]
    end
    subgraph Content["2 · Project content (per product)"]
        NF[need.yaml - light entry file]
        AR[artifacts/*.yaml]
        CR[changes/*.yaml - change records]
    end
    subgraph Services["3 · Services"]
        VAL[Validator]
        TRC[Trace queries]
        REN[Card renderer]
        GEN[Adapter generator]
    end
    subgraph Access["4 · Access"]
        CLI[CLI]
        MCP[MCP server]
    end
    subgraph Adapters["5 · Adapters (generated, never hand-edited)"]
        CL[Claude: CLAUDE.md + skills]
        AG[AGENTS.md]
        CU[Cursor / Copilot rules]
        SP[Generic system prompt]
    end
    Core --> Services
    Content --> Services
    Services --> Access
    GEN --> Adapters
    Access --> Adapters
```

| Layer | Contains | Knows about models? |
|---|---|---|
| **1 · Core** | Metamodel, type definitions, profiles, generated JSON Schema | No |
| **2 · Project content** | One product's artifacts: the need file, artifacts, change records | No |
| **3 · Services** | Validation, tracing, rendering, adapter generation | No |
| **4 · Access** | CLI for people and CI; MCP server for agents | No (MCP is an open protocol) |
| **5 · Adapters** | Model- and harness-specific instruction files | Yes, and only here |

**The rule:** dependencies point inward. Adapters depend on the core; the core never depends on an adapter.

## 3. Layer 1: Core

| File | Purpose |
|---|---|
| `metamodel.yaml` | Layers, conventions, relationship verbs, type index (with ownership), test levels, traceability rules, views |
| `types/*.atd.yaml` | One Artifact Type Definition per type: meaning, patterns, outgoing links, checklist, example |
| `profiles/*.profile.yaml` | Optional overlays that add terms, types, fields and stricter rules (section 7) |
| `schema/*.json` | JSON Schema generated from the core, so any language or model with structured output can validate artifacts |

Formats are deliberately plain: YAML for people, JSON Schema for machines. Both are readable by every major model and language.

## 4. Layer 2: Project content

Each product keeps its own artifacts in its own repository, separate from the Need2Node core.

**The light entry file.** A team starts with a single `need.yaml`: the job, its performer, a handful of desired outcomes and the guardrails. Anyone can write it in an afternoon. It plays the same role for a product that a personal context file (such as a TELOS file) plays for a person: one place an AI can read to understand what matters.

```yaml
need2node: 0.4.0
job:
  id: JOB-001
  statement: Keep my father stable and out of the hospital
  performer: Family caregiver
outcomes:
  - {id: DO-01, statement: Minimize the time it takes to notice fluid build-up}
  - {id: DO-03, statement: Minimize the time to alert the care team when readings cross a threshold}
guardrails:
  - {id: EJ-01, statement: Never send an alert the caregiver cannot act on}
```

As work proceeds, the rest of the model grows from this file: steps, capabilities, features, stories and tests, each as its own artifact under `artifacts/`. The need file is a valid starting point, not a separate format: the validator treats it as the top of the chain.

**Change records.** Every change an agent makes is logged in `changes/`, following the source paper:

```yaml
change: normalize PO numbers before ERP lookup
artifact: FEAT-12
step: STEP-002
target_outcome: DO-01
eval_delta: documents-found rate up on holdout; no regressions
guardrails: all passed
evidence: 42 failed retrievals in cycle traces
status: promoted          # proposed | promoted | rejected | escalated
approved_by: null         # required when a profile demands sign-off
```

## 5. Layer 3: Services

| Service | Does | Today |
|---|---|---|
| **Validator** | Checks the core for consistency, and project artifacts against the core and active profiles | `scripts/check.py` checks the core only |
| **Trace queries** | "Why does this exist?" (walk up to an outcome) and "What serves this outcome?" (walk down) | Not yet built |
| **Card renderer** | Turns any artifact or type into the compact human card defined in `views.card` | Not yet built |
| **Adapter generator** | Produces every file in Layer 5 from the core | Not yet built |
| **Ownership guard** | Rejects agent changes that their type's mutability does not allow, or that name no target outcome (TR-43) | Defined, not yet built |

Services are written once as a library. The CLI and the MCP server are thin wrappers around it.

## 6. Layer 4: Access

**CLI.** For people and CI pipelines: `n2n validate`, `n2n trace CAP-004`, `n2n card FEAT-04`, `n2n generate adapters`. CI runs `validate` on every pull request.

**MCP server.** For agents. MCP is an open protocol already supported by many harnesses, Claude included, so one server reaches many models. It exposes the services as tools, for example:

| Tool | Purpose |
|---|---|
| `get_type_definition` | Return an ATD so the agent writes artifacts correctly |
| `validate_artifact` | Check a draft before it is saved |
| `trace_up` / `trace_down` | Explain why an artifact exists, or what serves an outcome |
| `propose_change` | Submit a change with its target outcome; the ownership guard decides whether it is allowed, needs approval or is rejected |

Read access is broad. Write access always goes through `propose_change`, so ownership rules are enforced in one place, whatever harness calls it.

## 7. Profiles

A profile switches on extra strictness without changing the core. Profiles can:

- **Map terms** to a domain's vocabulary
- **Add types** that the domain needs
- **Add required fields**, such as approver and approval date
- **Raise rule severity**, from warning to error
- **Require change records and sign-off** for some or all changes

**Example: medical device profile** (illustrative; the mapping needs review by a regulatory specialist)

| Need2Node | Regulated term |
|---|---|
| Job, Desired Outcome | User need |
| Capability, Performance Criterion | Design input |
| Feature, Service, Component, Code | Design output |
| Test (Capability to Unit levels) | Verification |
| Test (Outcome level) | Validation |
| Emotional/Social Job guardrails | Risk controls |
| Ownership rules and change records | Basis for a predetermined change control plan |

Added types: `Hazard` and `RiskControl`. Added fields on every artifact: `approved_by`, `approved_on`, `version`. All rules become errors, and every agent change needs named human sign-off.

A team building a simple consumer app runs with no profile and none of this overhead.

## 8. Adapters

Adapters translate the core into the format each model or harness expects. They are **generated** and stamped with the metamodel version, so they can always be rebuilt and never drift.

| Target | Generated files |
|---|---|
| Claude (Claude Code, Claude apps) | `CLAUDE.md`, plus one skill per common task (write a capability, trace a story, review a change) |
| Harnesses that read AGENTS.md | `AGENTS.md` |
| Cursor, Copilot and similar editors | Their rules or instructions files |
| Any model via API | A generic system prompt, plus JSON Schemas for structured output and function calling |
| Any MCP-capable harness | Nothing extra: connect to the MCP server |

**Adding a new model or harness:** write one small template for the generator. No change to the core, the services or existing adapters.

## 9. The improvement loop

The architecture supports the five-stage loop from *Self-Improving Agents Through Jobs-to-be-Done*:

| Stage | Where it happens |
|---|---|
| Observe | Outside Need2Node: the team's tracing and observability tools |
| Attribute | Trace queries map a failure to a job step and outcome |
| Propose | An agent calls `propose_change`, naming the target outcome |
| Evaluate | Outcome and Guardrail tests (human-owned) plus the validator |
| Promote | A change record moves to `promoted`; profiles may require sign-off first |

Outcome-level and Guardrail-level tests are stored apart from agent-writable content and are never exposed to the optimiser through the MCP server.

## 10. Repository layout (target)

```
need2node/                      # this repository: the core and the tooling
  metamodel.yaml
  types/*.atd.yaml
  profiles/*.profile.yaml
  schema/                       # generated JSON Schema
  src/                          # services library
  cli/                          # n2n command
  mcp/                          # MCP server
  adapters/templates/           # one template per target
  docs/ARCHITECTURE.md

my-product/                     # a product team's repository
  need.yaml                     # light entry file
  artifacts/*.yaml
  changes/*.yaml
  CLAUDE.md, AGENTS.md, ...     # generated adapters
```

## 11. Versioning

- The metamodel uses semantic versioning. A new optional field is a minor change; a removed type or a renamed verb is a major change.
- Every project file and generated adapter records the metamodel version it was built against.
- The validator warns when a project is behind the current version and reports what would change on upgrade.

## 12. Build order

| Phase | Delivers |
|---|---|
| 1 | The remaining type definitions, plus the `need.yaml` entry format |
| 2 | Validator for project artifacts (not just the core), including TR-38 and TR-43 |
| 3 | JSON Schema generation and the adapter generator (Claude and AGENTS.md first) |
| 4 | MCP server with read tools, then `propose_change` |
| 5 | Medical device profile, reviewed with a regulatory specialist |

## 13. Open decisions

- File name and exact shape of the light entry file (`need.yaml` is a working name).
- Whether artifacts live one per file or grouped by type.
- Implementation language for the services library and MCP server.
- Version history for individual artifacts: in git only, or also inside each artifact.
