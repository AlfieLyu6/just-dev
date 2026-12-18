---
name: dev
description: "Choose a workflow for a coding task, from a small edit or bug fix to a feature, refactor, performance change or review. Clarify unresolved decisions and verify observable behavior. Use when the user selects the dev skill or asks the agent to choose a development workflow. Skip unrelated questions and standalone interviews."
---

# just-dev

Work in the user's language. Respect the repository's instructions, vocabulary, test commands and existing edits. Resolve the linked guides relative to this SKILL.md, even when the working directory is elsewhere. Use the host’s available tools and permissions. If a needed tool is unavailable, distinguish a suggested check from one you ran.

## Establish the stopping point

Use the current conversation to identify the requested outcome. If the user invokes this skill without a task and there is no task in progress, ask what they want to accomplish. Inspect the relevant entry point, callers, tests and local changes before asking about the design. Consult history when it can explain a constraint.

“Explain”, “plan only”, “review only” and “don't edit yet” limit the scope. In these modes leave the project unchanged. For implementation requests, continue through verification once material decisions are settled. For substantial tasks, briefly say what will change and how to check it.

## Choose by expected behavior

Choose the smallest applicable route. If a request mixes a regression and a new feature, restore the agreed behavior first and test the new behavior separately. Reassess if evidence changes the task. Read only the relevant guides.

| Intent | Route |
| --- | --- |
| Understand or plan | Trace actual callers. Separate facts from inference. For plans, describe trade-offs, ordering and acceptance examples, then stop. |
| Review only | Use [review](references/review.md). Report supported findings in order of impact. Do not patch. |
| Mechanical edit | Make the narrow edit, inspect the diff and check its immediate effect. Skip formal planning and interviews. |
| Restore expected behavior | Use the bug section of [delivery](references/delivery.md). Reproduce first. |
| Introduce behavior | Resolve material decisions below, then use the feature section of [delivery](references/delivery.md). |
| Preserve behavior while changing structure | Use the refactoring section of [delivery](references/delivery.md). Establish invariants first. |
| Improve speed or resource use | Use the performance section of [delivery](references/delivery.md). Compare equivalent workloads and results. |

**Risk applies across routes.** Before changing permissions, tenant boundaries, public contracts, durable data, concurrent writes or other hard-to-reverse behavior, read [review](references/review.md). Identify a counterexample and a recovery path even for a one-line change. Keep experiments isolated. The skill grants no authority to publish, push, deploy, or mutate live data.

## Clarify only decisions that change the outcome

- Resolve questions from code and prior decisions first. Follow conventions for reversible details. If one missing fact blocks progress, ask directly.
- For linked decisions affecting scope, contracts or failure behavior, or a requested deep interview, look up `grill-me` by name in the current agent’s skill list. Use the host’s native skill mechanism when available. Otherwise read its discovered SKILL.md if accessible. Follow its instructions, carry forward known facts and the original stopping point, and honor its completion rules. If it depends on another skill, check availability first.
- If the interview skill is absent, inaccessible or missing a dependency, say so briefly. Ask one consequential question at a time with a recommendation and its trade-off. Start with the decision that unlocks others. Do not change files while a material choice is unresolved.
- Summarize agreed behavior, exclusions and boundary examples. Honor a request for a spec alone. Resume the original route after decisions and any required confirmation, without repeating the interview. Never widen a read-only request.

## Finish with evidence

Check the final diff against the request and exercise the closest safe user-facing entry point. Report what changed, what you actually ran, the observed result and meaningful gaps. Keep simple answers short. If a check fails, investigate and rerun it when possible. Mark blocked checks explicitly.

When a failure recurs, prefer a narrow test, type, interface constraint or automated check that prevents it. Suggest broader improvements separately. Avoid unsolicited scaffolding, workflow changes and commits.
