# Need2Node (product development metamodel)

*A shared language for product teams and their AI helpers.*

## What this project is
A design language for building products from Jobs-to-be-Done through to code and tests.
Every artifact type is formally defined so people and tools can check that artifacts are valid and traceable.

Chain: Market → Job → Job Step → Desired Outcome → Capability → Solution → Product → Feature → Story → Service → System → Component → Code, with Tests verifying each layer.

## Files
```
metamodel.yaml          # single source of truth: layers, conventions, verbs, type index, tests, rules, views
types/*.atd.yaml        # one Artifact Type Definition (ATD) per type
scripts/check.py        # consistency checker: python3 -I scripts/check.py metamodel.yaml
```
Status: metamodel v0.3.0. Only `types/capability.atd.yaml` is written so far; 26 ATDs remain.

## Core concepts
- **Metamodel** = the set of ATDs + the rules connecting them (defines the language, not the content).
- **ATD** = definition of one artifact type. YAML is the only source; human views are generated from it.
- **Layers:** problem, solution, implementation, verification.
- **27 types.** The ~20 test types from the original taxonomy are collapsed into one `Test` type with `level` (Outcome, Capability, Feature, Story, Unit, …) and `quality` (Performance, Security, Privacy, …).
- Added beyond the original taxonomy: `PerformanceCriterion` (PC) and `FeatureCriterion` (FC).

## Rules to follow
1. **Each relationship is declared once, in the SOURCE type's ATD** (outgoing links only).
   Inverses (e.g. `enabledBy`, `requiredBy`) are derived by tooling. An ATD may list them under `derived:` for readers, but that list is never authoritative.
2. `metamodel.yaml` defines relationship **verbs** (each with a unique inverse), not which types use them.
3. Traceability rules have a `kind`:
   - `local`: one hop, outgoing. Move it into the source ATD once that ATD exists, then delete it from the metamodel (TR-03 is already moved).
   - `incoming`, `path`, `check`: these stay in the metamodel.
4. Rules apply only to `Validated` and `Active` artifacts. Links to `Retired` artifacts don't count.
5. IDs use `{PREFIX}-{000}`. **All tests use `TST-`**, never CT-, FT- or ST-.
6. Every ATD must contain all `atdStructure.required` sections: type, prefix, layer, owner, status, definition, isNot, patterns (name, statement), measuredBy, relationships, checklist, example.
7. Run `scripts/check.py` after every metamodel change; it must report no issues.

## Writing patterns
| Type | Name | Statement / format |
|---|---|---|
| Capability | Ability to [verb] [object] [qualifier] | In order to [job], I need [ability], so I can [outcome] |
| Feature | Noun phrase | In order to [capability], I need [feature], so I can [benefit] |
| User Story | Short action | In order to [goal], I need [action], so I can [benefit] |
| Performance / Feature Criterion | n/a | [Metric] of [object] is [target] under [condition] |
| Acceptance Criterion | n/a | Given / When / Then |
| Desired Outcome | n/a | Minimize/Increase + metric + object + context |

Key distinctions:
- **Capability** = *what* must be possible. It's technology-agnostic and measured by performance criteria. Use the swap test: no technology may be named.
- **Feature** = *how* the product delivers part of a capability. Its feature criteria are its share of the capability's targets.
- **Story** = temporary unit of work, closed when done.

## Human view ("card")
Defined in `metamodel.yaml → views.card`. The style is formatted, with minimal prose and tables over paragraphs. The sections are:
1. Header
2. One-line definition
3. Patterns table
4. Upstream / downstream links
5. Checklist
6. Example, with its statement and a criteria table

## Running example: heart-failure home-monitoring app
- **JOB-001:** Keep my father stable and out of the hospital.
- **STEP-002:** Monitor daily symptoms.
- **Outcomes:** DO-01 to DO-04.
- **CAP-004:** Ability to detect early warning signs of worsening.
- **Criteria:**
  - PC-01: breach flagged within 1 hr
  - PC-02: at least 95% of days complete
  - PC-03: caregiver alerted within 5 min
  - PC-04: 30-day trend ready before every visit
- **Features:**
  - FEAT-01 daily check-in
  - FEAT-02 scale sync
  - FEAT-03 threshold rules
  - FEAT-04 caregiver alerts
  - FEAT-05 reminders
  - FEAT-06 trend report
- **Test:** TST-004 (Capability level).
- Clinical thresholds are placeholders; real values come from the care team.

## Open decisions (ask before choosing)
- Emotional and social jobs: separate types, or fields on Job?
- Version history for individual artifacts.
- The `testLevelMatchesTarget` check (TR-38) is defined but not yet implemented in `check.py`.

## Working style
The user is an experienced architect (former Java developer). Keep answers short and formatted, with tables over prose.
