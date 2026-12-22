# Example: Tool Insert Library and Bin Builder

A full product modelled in Need2Node, from one job down to planned code and tests. Start with `need.yaml`.

| File | Contains | Artifacts |
|---|---|---|
| `need.yaml` | Light entry file: job, key outcomes, guardrails | n/a |
| `artifacts/problem.yaml` | Market, job, steps, outcomes, emotional and social jobs | 33 |
| `artifacts/solution.yaml` | Capabilities, criteria, features, NFRs, architecture | 70 |
| `artifacts/implementation.yaml` | Stories, scenarios, services, components, planned code | 101 |
| `artifacts/verification.yaml` | Tests at every level | 77 |

**Status:** all 281 artifacts are `Draft`. Numeric targets are proposals.

**Known gap:** `artifacts/problem.yaml` refers to `changes/CHG-001.yaml`, which is not in this repository yet.

The app's code will live in its own repository. When that starts, these files move there and this folder becomes a link.
