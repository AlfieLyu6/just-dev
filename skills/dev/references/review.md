# Review and risk

## Before changing sensitive behavior

Identify who could be affected and what would reveal a failure. Pick a counterexample that would invalidate the approach and decide how to stop safely or recover. In plan-only mode describe these checks without executing mutations.

| Boundary | Counterexample |
| --- | --- |
| Access control | Try another tenant's fixture with the optional flag enabled. Verify both absence of leaked results and absence of writes. |
| Public API, CLI or MCP | Replay an older request including omitted, empty and invalid fields. Compare output shape, defaults and errors. |
| Deletion or migration | Simulate interruption and replay on a disposable copy. Check invariants and distinguish reverting code from restoring data. |
| Concurrency or retries | Model an interleaving or retry after a timeout. Count effects as well as checking final state. |

Prefer isolated fixtures or read-only observation. Do not exercise destructive paths against real data to demonstrate a risk. Report gaps if the environment lacks a safe reproduction.

## Review the outcome

Read the contract and the changed paths from a caller's perspective. Try to falsify the most consequential assumption. Include failure paths and check whether the tests would catch the regression.

Lead with findings ordered by impact. Give the location, trigger, observable consequence and evidence. Separate reproduced behavior from static deductions and open questions. If there are no substantive findings, say so and identify meaningful gaps. Stop here for review-only work.

During implementation, address confirmed in-scope problems and rerun the counterexample and normal case. For sensitive changes describe the boundary tested, remaining exposure and recovery options. Distinguish a proposed recovery plan from a tested one.
