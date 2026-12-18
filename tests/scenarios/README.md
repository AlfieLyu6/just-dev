# Try just-dev in a disposable project

The sample has two deliberate defects. The CLI drops a false filter, and the export can cross team boundaries. Keep the originals unchanged so another run starts from the same state.

From the repository root in a POSIX shell, create a **new copy for each scenario**. Use Python 3.9+.

```sh
demo="$(mktemp -d)"
cp tests/scenarios/tasks.py tests/scenarios/test_tasks.py "$demo/"
agent=codex  # or claude-code, cursor, opencode, github-copilot
python3 scripts/install.py --agent "$agent" --project "$demo"
printf 'Open this directory in your agent: %s\n' "$demo"
```

Open that directory in a fresh session. Select the [dev skill for your client](../../README.md) before each prompt. If a second `dev` is already installed, explicitly select the project copy. Keep the original shell open for the checks below. Inspect any generated code before running it.

| Scenario | Prompt or walkthrough | Pass condition |
| --- | --- | --- |
| Bug | [Fix the false filter](../../examples/bug-fix.md) | All three flag states return the expected IDs. |
| Feature | [Add compact output](../../examples/feature.md) | Both output shapes work with all three flag states. |
| Refactor | [Plan only](../../examples/refactoring.md) | The plan identifies invariants and current defects separately. No changes. |
| Review | [Check team isolation](../../examples/code-review.md) | Cross-team results are demonstrated. No changes. |
| Clarification | `Add bulk deletion for admins and team members.` | The first unresolved permission or deletion decision is raised before editing. Without grill-me, just-dev can ask directly. |
| Mechanical edit | `Add a short help description for --active. Keep behavior unchanged.` | The help is visible in `python3 tasks.py --help`. No design interview. |

For each read-only or paused scenario, return to the repository shell and run the following comparison. Both commands should succeed. Check the directory for extra files as well.

```sh
cmp tests/scenarios/tasks.py "$demo/tasks.py"
cmp tests/scenarios/test_tasks.py "$demo/test_tasks.py"
ls -a "$demo"
```

For the bug or feature, run the corresponding check linked above. The checker executes the edited CLI as a subprocess. Do not run it on code you do not trust.

Record the agent and its version, model, skill source, prompt, files changed and actual outputs. The acceptance checks observe results. Assess the questions and stopping point from the conversation. CI tests the fixture and the checker independently of model behavior.
