# 0001: Repository layout

**Status:** Proposed · December 2026

## Decision
1. Need2Node stays in **one repository** while the metamodel is still changing.
2. This repository holds **Need2Node only**: the framework, its tooling and its documentation.
3. Products built with Need2Node, such as the Tool Insert Library, keep **both their model files and their code in their own repository**.
4. The core files stay where they are. The parts map onto the layout in `docs/ARCHITECTURE.md`, section 13.
5. Every folder below exists from the start. Until work begins, it holds a short README with its purpose and status.

| Part | Where | Today |
|---|---|---|
| Spec | `metamodel.yaml`, `types/`, `schema/` | Metamodel and 1 of 29 types |
| Operating system | `src/`, `cli/` | `scripts/check.py` only |
| Interface (UI) | `web/` | Not started |
| Interface with other tools | `mcp/`, `adapters/` | Not started |
| Compliance layer (optional) | `profiles/` | Not started |
| Example | The product's own repository | Tool Insert Library repository not created yet |

## Why
- A metamodel change often touches the checker, adapters and UI together. One repository makes that one commit.
- A separate app repository tests Need2Node from the outside, as any other team would use it.

## Split later if
- The compliance layer or web app is licensed, sold or kept private separately.
- Someone else maintains an adapter, or it needs its own release schedule.
