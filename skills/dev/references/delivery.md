# Delivery

Use the relevant section and choose the cheapest check that can disprove the claim. Start focused and widen coverage according to callers and risk.

## Bug fix

Find the source of the expectation and the smallest input that violates it. Try the original entry point. For intermittent failures, capture timing, environment and frequency before changing variables.

Turn the reproduction into a regression test when feasible. Confirm that it fails for the reported reason, fix the cause and retry both the original input and a neighboring passing case. If reproduction fails, describe the evidence limit and narrow the hypothesis before editing.

A boolean filter illustrates the boundary. Exercise an omitted flag, an explicit false and an explicit true. Use records that must match and records that must be excluded. Check the returned IDs.

## Feature

Start with a concrete input, observable result and important exception. For complex changes name exclusions. Sketch the caller's use first, then decide which module owns the policy, errors and types. Look for existing behavior to reuse.

For consequential choices compare options against the same constraints, including compatibility, complexity, recovery and how to test. Reuse the project's glossary and decision records where appropriate. Record lasting trade-offs only when requested or expected in the project.

Deliver one behavior through the public interface at a time. Write one failing test, check its cause, implement enough to pass and repeat. Derive expected results from an independent example. With no suitable test harness, use a small repeatable demonstration. For a filtered export, first check a single page. Then open the actual multi-page artifact and compare IDs for omissions and duplicates.

## Refactoring

Name outputs, errors and side effects that must survive. Capture missing coverage with characterization tests or before-and-after samples. Move callers in small groups. Check external consumers before removing an old interface. Keep unrelated behavior changes separate.

## Performance

Choose a metric and fixed inputs. Record the original result, workload, runtime conditions, warm-up and sample count. Compare under the same conditions and check output equivalence. Report variation and costs. Avoid claiming a speedup when the comparison is inconclusive.

## Evidence by interface

- **API and MCP** — Exercise the request boundary. Distinguish a real client call, a protocol test and a function test. Verify errors and effects as well as response shape.
- **CLI** — Check exit status, stdout and stderr. Reopen generated artifacts.
- **UI** — Exercise the interaction and inspect the resulting state.
- **Data** — Compare rows, cardinality and ordering where relevant. For query tuning inspect the plan with representative inputs.
