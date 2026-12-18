# How a task moves through just-dev

The agent chooses a route from the requested outcome and the evidence it finds in the project.

```mermaid
flowchart TD
  A[Read the request and the relevant code] --> B{What should be delivered?}
  B -->|Explanation or plan| C[Trace evidence and stop at the requested scope]
  B -->|Review| D[Try a counterexample and report findings]
  B -->|Change| E{Consequential decisions unresolved?}
  E -->|Yes| F[Use grill-me if available or ask directly]
  F --> G[Carry forward the agreed examples]
  E -->|No| G
  G --> H[Choose the smallest delivery route]
  H --> I[Check sensitive boundaries before editing]
  I --> J[Implement and exercise the relevant entry point]
  J --> K[Report evidence and remaining uncertainty]
```

The requested stopping point takes priority. If a discussion ends with “write a spec only”, stop after the spec. Carry prior decisions forward when the user later asks for implementation.

| Delivery route | First useful evidence | Completion evidence |
| --- | --- | --- |
| Mechanical edit | Current text and its source | Actual output or narrowly inspected diff |
| Regression | Failing input with a known expectation | Same input passes and neighbors still work |
| Feature | Caller example and important exception | Each behavior exercised at a public boundary |
| Refactor | Existing outputs, errors and effects | Equivalent observations after migrating callers |
| Performance | Representative baseline and reference result | Comparable measurements and equivalent results |

**Risk is independent of the route.** A new CLI flag can change an output contract. A one-line condition can expose another team's rows. Test the boundary at risk, rather than counting lines. Recovery for a destructive data change needs more than a code rollback.

The installed [entry point](../skills/dev/SKILL.md) selects the [delivery guide](../skills/dev/references/delivery.md) and [review guide](../skills/dev/references/review.md) as needed. This document explains the design. Only the skill folder is required at runtime.
