# 0001: Repository layout

**Status:** Proposed · December 2026

## Decision
1. Need2Node stays in **one repository** while the metamodel is still changing.
2. The Tool Insert Library **app code gets its own repository**.
3. The app's **model files live in `examples/`** until that repository exists, then move there. There is only ever one copy.
4. The core files stay where they are. The five parts map onto the layout in `docs/ARCHITECTURE.md`, section 13.

| Part | Where | Today |
|---|---|---|
| Spec | `metamodel.yaml`, `types/`, `schema/` | Metamodel and 1 of 29 types |
| Operating system | `src/`, `cli/` | `scripts/check.py` only |
| Interface (UI) | `web/` | Not started |
| Interface with other tools | `mcp/`, `adapters/` | Not started |
| Example | `examples/tool-insert-library/` | Modelled, all Draft |

## Why
- A metamodel change often touches the checker, adapters, UI and example together. One repository makes that one commit.
- A separate app repository tests Need2Node from the outside, as any other team would use it.

## Split later if
- The compliance layer or web app is licensed, sold or kept private separately.
- Someone else maintains an adapter, or it needs its own release schedule.
