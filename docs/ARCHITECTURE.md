# Need2Node Architecture

*Status: draft v0.2 · December 2026 · Applies to metamodel v0.4.0*

## 1. The idea in one picture

Need2Node keeps a single, model-free definition of how product work fits together. Everything else, such as AI adapters, compliance rules and each customer's quality system, is layered around it and can be swapped without touching the core.

```mermaid
flowchart TB
    U["👤 People and 🤖 AI agents"]
    A["<b>Ways in</b><br/>Web app · Command line · MCP server for agents"]
    C["<b>Compliance layer</b> (optional)<br/>Profiles: medical, fintech · Customer quality-system mapping"]
    S["<b>Services</b><br/>Validate · Trace · Render cards · Generate adapters · Ownership guard"]
    P["<b>Product content</b><br/>need.yaml · Artifacts · Change records"]
    K["<b>Core</b> (model-agnostic)<br/>metamodel.yaml · Type definitions · JSON Schema"]
    U --> A --> C --> S
    S --> P
    S --> K
    style C stroke-dasharray: 5 5
    style K stroke-width:3px
```

Read it top to bottom: people and agents come in through the web app, the command line or the MCP server. If a compliance layer is switched on, it translates terms and adds stricter rules. The services do the work against the product's content, and everything is checked against the core.

## 2. Goals

1. **Model-agnostic core.** The definitions never mention a specific model, vendor or tool.
2. **One source of truth.** Docs, prompts, rules files and schemas are all generated from the core.
3. **Light by default, strict when needed.** A team can start with one small file. Regulated teams switch on a compliance layer.
4. **People own the what, agents own the how.** Ownership rules live in the core, not in each tool.
5. **Fit the customer, not the other way round.** A customer's existing quality system is mapped onto Need2Node; they never have to rewrite their procedures.
6. **Cheap, disposable adapters.** Supporting a new model or harness means a small template, not a change to the core.

## 3. Layers at a glance

| Layer | Contains | Knows about AI models? |
|---|---|---|
| **Core** | Metamodel, type definitions, generated JSON Schema | No |
| **Product content** | One product's need file, artifacts and change records | No |
| **Services** | Validation, tracing, card rendering, adapter generation, ownership guard | No |
| **Compliance** (optional) | Profiles for regulated domains, plus one quality-system mapping per customer | No |
| **Ways in** | Web app, command line, MCP server | No (MCP is an open protocol) |
| **Adapters** | Instruction files for each model or harness | Yes, and only here |

**The rule:** dependencies point inward. Outer layers depend on the core; the core never depends on them.

### 3.1 Architectural style: hexagonal (ports and adapters)

Need2Node follows the **hexagonal architecture** (ports and adapters), in line with **clean architecture**'s dependency rule. The metamodel and its rules form the domain at the centre. The domain defines **ports**, which are interfaces it owns. **Adapters** outside the hexagon plug into those ports, so any adapter can be replaced without changing the domain.

```mermaid
flowchart LR
    subgraph DRIVING["Driving adapters: call in"]
        WEB["Web app"]
        CLI["Command line"]
        MCPA["MCP server"]
    end
    subgraph HEX["Need2Node hexagon"]
        IN(["Driving ports<br/>validate · trace · render · propose_change"])
        subgraph APP["Application services"]
            POL["Compliance policies<br/>profiles + QMS mappings, loaded as data"]
            subgraph DOM["Domain"]
                CORE["Metamodel · type definitions · rules · ownership"]
            end
        end
        OUT(["Driven ports<br/>ArtifactStore · AuditLog · ModelGateway · DocumentRenderer"])
    end
    subgraph DRIVEN["Driven adapters: called out to"]
        GIT["Git repository"]
        DB["Database / append-only log"]
        LLM["Any LLM provider"]
        TPL["Customer document templates"]
    end
    WEB --> IN
    CLI --> IN
    MCPA --> IN
    IN --> APP
    APP --> OUT
    OUT --> GIT
    OUT --> DB
    OUT --> LLM
    OUT --> TPL
```

| Part | In Need2Node |
|---|---|
| **Domain** | The metamodel: types, relationship verbs, traceability rules, ownership levels |
| **Application services** | Validate, trace, render, the ownership guard and the improvement loop. Compliance profiles and quality-system mappings are applied here as **policies loaded from data**, so the domain stays free of any one regulation. |
| **Driving ports** | The operations the outside world can request: `validate`, `trace_up` / `trace_down`, `render_card`, `propose_change` |
| **Driving adapters** | Web app, command line, MCP server |
| **Driven ports** | Interfaces the application needs: `ArtifactStore`, `AuditLog`, `ModelGateway`, `DocumentRenderer` |
| **Driven adapters** | Git for artifacts, a database for the inbox and append-only audit log, any LLM provider behind the model gateway, and each customer's document templates |

**What this buys us**
- **Swap the model:** a new LLM provider is a new `ModelGateway` adapter.
- **Swap the storage:** artifacts could live in Git today and in Jira or a requirements tool tomorrow, through a new `ArtifactStore` adapter. This is how Need2Node can sit on top of existing tools rather than replace them.
- **Swap the channel:** the web app, command line and MCP server all call the same driving ports, so the rules are enforced identically everywhere.
- **Test the domain alone:** the rules can be tested without a database, a UI or a model.

**A note on the word "adapter".** The generated instruction files (CLAUDE.md, AGENTS.md, editor rules; section 12) are a different kind of adapter. They don't plug into a port. They are documentation generated from the domain, telling an outside AI agent how to drive Need2Node through the MCP server correctly.

## 4. The core: from need to node

The core defines the chain every product follows, from the customer's need down to running code, with tests checking every layer.

```mermaid
flowchart LR
    subgraph PROB["Problem: owned by people"]
        JOB["Job"] --> STEP["Job Step"] --> DO["Desired Outcome"]
        EJ["Emotional / Social Job"] -. constrains .-> JOB
    end
    subgraph SOL["Solution"]
        CAP["Capability"] --> FEAT["Feature"]
    end
    subgraph IMP["Implementation: mostly agents"]
        STORY["Story"] --> SVC["Service"] --> CODE["Code"]
    end
    DO --> CAP
    FEAT --> STORY
    TST["Tests at every level"] -. verify .-> DO
    TST -. verify .-> CAP
    TST -. verify .-> CODE
```

| File | Purpose |
|---|---|
| `metamodel.yaml` | Layers, conventions, relationship verbs, type index (with ownership), test levels, traceability rules, views |
| `types/*.atd.yaml` | One Artifact Type Definition per type: meaning, patterns, links, checklist, example |
| `schema/*.json` | JSON Schema generated from the core, so any language or model can validate artifacts |

Formats are deliberately plain: YAML for people, JSON Schema for machines.

## 5. Who may change what

Every type carries an ownership level. This is what keeps self-improving agents from drifting away from the real need.

```mermaid
flowchart LR
    subgraph WHAT["WHAT the job is: people"]
        H["Human only<br/>Job, performer, guardrails"]
        HA["Human approval<br/>Job Step, Capability, criteria, architecture"]
    end
    subgraph HOW["HOW it is done: agents"]
        AP["Agent may propose<br/>Desired Outcome (never delete)"]
        AG["Agent may edit<br/>Features, stories, code, most tests"]
    end
    AG -- "proposes add/remove" --> HA
    AP -- "people confirm" --> H
```

Outcome-level and Guardrail-level tests are always human-owned and kept out of the agents' reach.

## 6. Product content

Each product keeps its own artifacts in its own repository, separate from the Need2Node core. The one exception is `examples/`, which holds a sample product until its own repository exists (see `docs/decisions/0001-repository-layout.md`).

**The light entry file.** A team starts with one `need.yaml`: the job, its performer, a few desired outcomes and the guardrails. It can be written in an afternoon, and it does for a product what a personal context file (such as a TELOS file) does for a person: one place an AI can read to understand what matters.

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

```mermaid
flowchart LR
    N["need.yaml<br/>job, outcomes, guardrails"] --> G1["+ steps and capabilities"] --> G2["+ features and stories"] --> G3["+ code and tests"]
```

The rest of the model grows from this file as work proceeds.

**Change records.** Every change an agent makes is logged in `changes/`, following the source paper:

```yaml
change: normalize PO numbers before ERP lookup
artifact: FEAT-12
target_outcome: DO-01
eval_delta: documents-found rate up on holdout; no regressions
guardrails: all passed
evidence: 42 failed retrievals in cycle traces
status: promoted          # proposed | promoted | rejected | escalated
approved_by: null         # required when a profile demands sign-off
```

## 7. Services

| Service | Does | Today |
|---|---|---|
| **Validator** | Checks the core, and product artifacts against the core and active compliance rules | Core only (`scripts/check.py`) |
| **Trace** | "Why does this exist?" (walk up to an outcome) and "What serves this outcome?" (walk down) | Not yet built |
| **Card renderer** | Turns any artifact into the compact card defined in `views.card` | Not yet built |
| **Adapter generator** | Produces every adapter file from the core | Not yet built |
| **Ownership guard** | Allows, routes for approval, or rejects each proposed change (TR-43) | Defined, not yet built |

Services are written once as a library; every way in is a thin wrapper around it.

## 8. Ways in

| Channel | For | Examples |
|---|---|---|
| **Web app** | People | Write the need file, browse cards, explore the trace graph, and approve or reject agent proposals in an **inbox** |
| **Command line** | People and CI | `n2n validate`, `n2n trace CAP-004`, `n2n card FEAT-04`, `n2n generate adapters` |
| **MCP server** | AI agents | `get_type_definition`, `validate_artifact`, `trace_up`, `trace_down`, `propose_change` |

The web app barely needs a model of its own: writing, browsing, tracing and approving are ordinary software. Where it does call a model (for example "draft outcomes from these interview notes"), it goes through one small model gateway, so the provider is a configuration setting.

**How an agent change flows**

```mermaid
sequenceDiagram
    participant A as AI agent (any model)
    participant M as MCP server
    participant G as Ownership guard
    participant E as Tests and validator
    participant I as Web app inbox
    participant P as Person
    participant L as Audit log
    A->>M: propose_change(artifact, target outcome)
    M->>G: Is this change allowed for this type?
    alt Not allowed, or no target outcome
        G-->>A: Rejected
    else Allowed
        G->>E: Run outcome and guardrail tests
        E-->>G: Results
        alt Needs human approval
            G->>I: Add to inbox
            P->>I: Approve or reject
        end
        G->>L: Record decision, who, when, evidence
    end
```

Write access always goes through `propose_change`, so the ownership rules are enforced in one place, whatever model or harness is calling.

## 9. Compliance layer

Compliance sits on top of the core as its own, optional layer. It has two parts: **profiles**, which carry the rules of a regulated domain, and **quality-system mappings**, which fit Need2Node to one customer's existing quality system.

```mermaid
flowchart TB
    CORE["Need2Node core<br/>same for everyone"]
    MED["Medical device profile"]
    FIN["Fintech profile"]
    QA["Customer A mapping"]
    QB["Customer B mapping"]
    VA["Customer A sees their own<br/>terms, roles and documents"]
    VB["Customer B sees their own<br/>terms, roles and documents"]
    CORE --> MED
    CORE --> FIN
    MED --> QA --> VA
    MED --> QB
    FIN --> QB --> VB
```

Customer B in the diagram builds a health app that takes payments, so it stacks both profiles. A team building a simple consumer app uses no profile and none of this overhead.

### 9.1 Profiles

A profile switches on strictness for a domain without changing the core. A profile can:

- **List the standards** it supports, and which rules and records back each clause
- **Add types** the domain needs
- **Add required fields**, such as approver and approval date
- **Raise rule severity**, from warning to error
- **Require change records and named sign-off**
- **Include decision trees**, for example to guide device classification

**Example: medical device profile** (illustrative; needs review by a regulatory specialist)

| Need2Node | Regulated term |
|---|---|
| Job, Desired Outcome | User need |
| Capability, Performance Criterion | Design input |
| Feature, Service, Component, Code | Design output |
| Test (Capability to Unit levels) | Verification |
| Test (Outcome level) | Validation |
| Emotional/Social Job guardrails | Risk controls |
| Ownership rules and change records | Basis for a predetermined change control plan for AI-enabled devices |

- **Standards typically in scope:** ISO 13485 (quality system), ISO 14971 (risk management), IEC 62304 (software life cycle), IEC 62366-1 (usability), FDA quality system regulation and 21 CFR Part 11 (electronic records and signatures), EU MDR, and medical device cybersecurity requirements. Which apply depends on market and device class.
- **Added types:** `Hazard`, `RiskControl`.
- **Added fields on every artifact:** `approved_by`, `approved_on`, `version`.
- **Classification helpers:** decision trees for IEC 62304 software safety class and EU MDR Rule 11, modelled on public guides such as the TGA's classification decision trees. The tool suggests; a person decides.

**Example: fintech profile** (illustrative): audit trails, separation of duties between author and approver, and mappings to frameworks such as PCI DSS and SOX controls.

> **What a profile can and cannot claim.** Compliance belongs to the company making the product; a tool cannot make anyone compliant. The honest claim is *"built to support compliance with these standards"*, backed by a clause-by-clause mapping, validation of the tool itself, and independent review by a regulatory specialist.

### 9.2 Quality-system mappings

Companies in regulated industries already have a validated, audited quality system, with procedures their staff are trained on. Changing it means change control, retraining and possibly a new audit, so **Need2Node adapts to them**. Each customer gets one mapping file that translates their quality system onto Need2Node.

```mermaid
flowchart LR
    subgraph THEIRS["Customer's quality system"]
        T1["Design Input"]
        T2["Software Requirement"]
        T3["Draft / In Review / Approved"]
        T4["QA Manager signature"]
        T5["Design History File, Trace Matrix"]
    end
    MAP{{"Mapping file"}}
    subgraph OURS["Need2Node"]
        O1["Capability + Performance Criteria"]
        O2["Feature or Story"]
        O3["Draft / Validated / Active"]
        O4["Approval rule in the inbox"]
        O5["Generated documents in their templates"]
    end
    T1 --> MAP --> O1
    T2 --> MAP --> O2
    T3 --> MAP --> O3
    T4 --> MAP --> O4
    T5 --> MAP --> O5
```

A mapping covers four things:

| Part | Maps | Example |
|---|---|---|
| **Terms** | Their document and item types to Need2Node types | "Design Input" → Capability + Performance Criteria |
| **States** | Their workflow states to Need2Node statuses | "In Review" → Validated |
| **Roles and sign-offs** | Who approves what, in what order, and what each signature means | Software requirements need QA Manager, then Engineering Lead |
| **Outputs** | Their auditors' documents, generated in their templates | Design History File, trace matrix, risk file |

It also carries their ID formats, so artifacts appear with the numbers people already know.

```yaml
# mappings/acme-medical.qms.yaml (illustrative)
customer: Acme Medical
profiles: [medical-device]
terms:
  Design Input: [Capability, PerformanceCriterion]
  Software Requirement: [Feature, UserStory]
states:
  Draft: Draft
  In Review: Validated
  Approved: Active
signoffs:
  Feature: [{role: QA Manager, meaning: reviewed for compliance},
            {role: Engineering Lead, meaning: technically approved}]
ids:
  Capability: "DI-{number:4}"
outputs:
  - {document: Design History File, template: acme/dhf.docx}
  - {document: Trace Matrix, template: acme/trace.xlsx}
```

**Creating a mapping.** An AI can read the customer's procedures and draft the mapping. A quality person reviews it, and once approved it sits under the customer's own change control, like any other controlled document.

## 10. Records and audit trail

Git already stamps every change with an author, a date and what changed, but on its own that is not enough for a regulated record: commit dates can be set by hand and history can be rewritten. When a profile requires it, Need2Node keeps two records side by side.

```mermaid
flowchart LR
    CH["A change is approved"] --> GIT["Git<br/>holds the content"]
    CH --> LOG["Append-only audit log<br/>holds the official record:<br/>who, what, when, why"]
    GIT -. "protected branch,<br/>signed commits" .-> GIT
    LOG -. "server-set time,<br/>no edits or deletes" .-> LOG
```

- **Protected main branch:** no force pushes, no rewritten history.
- **Signed commits:** proof of who made each change.
- **Append-only audit log:** the server sets the time, and every sign-off and its meaning is recorded there and never altered.

## 11. The improvement loop

The architecture supports the five-stage loop from *Self-Improving Agents Through Jobs-to-be-Done*.

```mermaid
flowchart LR
    O["Observe<br/>traces, overrides"] --> AT["Attribute<br/>which step and outcome was hurt?"]
    AT --> PR["Propose<br/>one change, one target outcome"]
    PR --> EV["Evaluate<br/>outcome tests + guardrails"]
    EV -->|improves, no regressions| PM["Promote<br/>canary, then roll out"]
    EV -->|regresses| RJ["Reject"]
    EV -->|needs new step or outcome| ES["Escalate to a person"]
    PM --> O
    ES -. "confirmed by research" .-> O
```

| Stage | Where it happens |
|---|---|
| Observe | The team's own tracing and observability tools |
| Attribute | Trace service maps a failure to a job step and outcome |
| Propose | Agent calls `propose_change` with its target outcome |
| Evaluate | Human-owned outcome and guardrail tests, plus the validator |
| Promote | Change record moves to `promoted`; profiles may require sign-off first |

## 12. Adapters

Adapters translate the core into the format each model or harness expects. They are generated, stamped with the metamodel version, and never edited by hand.

```mermaid
flowchart LR
    CORE["Core"] --> GEN["Adapter generator"]
    GEN --> CL["Claude<br/>CLAUDE.md + skills"]
    GEN --> AGM["AGENTS.md"]
    GEN --> ED["Cursor / Copilot rules"]
    GEN --> SP["Generic system prompt<br/>+ JSON Schemas"]
    MCPS["MCP server"] --> ANY["Any MCP-capable harness"]
```

**Adding a new model or harness:** write one small template for the generator. Nothing else changes.

## 13. Repository layout (target)

```
need2node/                        # this repository: core and tooling
  metamodel.yaml
  types/*.atd.yaml
  profiles/*.profile.yaml         # medical-device, fintech, ...
  schema/                         # generated JSON Schema
  src/                            # services library
  cli/                            # n2n command
  mcp/                            # MCP server
  web/                            # web app
  adapters/templates/             # one template per target
  examples/                       # products modelled in Need2Node
  docs/ARCHITECTURE.md
  docs/decisions/                 # decision records

my-product/                       # a product team's repository
  need.yaml                       # light entry file
  artifacts/*.yaml
  changes/*.yaml
  mappings/*.qms.yaml             # only if a quality system is mapped
  CLAUDE.md, AGENTS.md, ...       # generated adapters
```

**Suggested stack** (open to change): Python services (the checker is already Python), a TypeScript web front end, Git for artifacts, and a relational database for the inbox and audit log.

## 14. Versioning

- The metamodel uses semantic versioning. A new optional field is a minor change; a removed type or renamed verb is a major change.
- Every product file, mapping and generated adapter records the version it was built against.
- The validator warns when a project is behind and reports what would change on upgrade.

## 15. Build order

| Phase | Delivers |
|---|---|
| 1 | Remaining type definitions, plus the `need.yaml` entry format |
| 2 | Validator for product artifacts, including TR-38 and TR-43 |
| 3 | JSON Schema and adapter generation (Claude and AGENTS.md first) |
| 4 | MCP server: read tools, then `propose_change` |
| 5 | Web app, starting with the approval inbox |
| 6 | Compliance layer: medical device profile and quality-system mappings, reviewed with a regulatory specialist |

## 16. Open decisions

- Final name and shape of the light entry file (`need.yaml` is a working name).
- Whether artifacts live one per file or grouped by type.
- Implementation language for services and the MCP server.
- Version history for individual artifacts: in Git only, or also inside each artifact.
- How profiles that conflict are resolved when stacked.
