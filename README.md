# just-dev

[简体中文](README.zh-CN.md) · [Try a sample](tests/scenarios/README.md) · [Workflow guide](docs/workflows.md) · [MIT](LICENSE)

**One Codex skill for choosing how much process a coding task needs.**

Give `$dev` an outcome. A broken filter gets a failing test. A request to delete records across teams starts with a permissions question. A review ends with evidence and leaves the code alone.

```text
$dev Fix --active no. With no flag, the CLI should still return all tasks.
```

On the [sample CLI](tests/scenarios/tasks.py), four tasks come back when only two should. A good run shows the failure, fixes the distinction between false and missing, and checks all three calls.

| Command | Before | Expected after |
| --- | --- | --- |
| `python3 tasks.py --active no` | 1, 2, 3, 4 | **2, 4** |
| `python3 tasks.py --active yes` | 1, 3 | 1, 3 |
| `python3 tasks.py` | 1, 2, 3, 4 | 1, 2, 3, 4 |

## Install

Choose **one** method. If you already use a skill named `dev`, check its location first to avoid ambiguous selection. The skill itself is Markdown and YAML. It needs no background service or API key of its own.

### From a downloaded copy

Run from the extracted repository root with Python 3.9+. Replace the sample path with an existing project directory.

```sh
python3 scripts/install.py --project /path/to/project
```

For a user-wide copy, run `python3 scripts/install.py --user` instead. The installer copies only [skills/dev](skills/dev) to `.agents/skills/dev` under the selected root or home directory. It works offline and refuses to overwrite an existing destination. You can also copy that folder manually. See [Codex skill locations](https://developers.openai.com/codex/skills/).

### From GitHub

From the target project, replace `OWNER` with the GitHub account or organization hosting this repository. The [Skills CLI](https://github.com/vercel-labs/skills) needs Node.js and network access.

```sh
npx skills add OWNER/just-dev --skill dev -a codex
```

Open the target project in Codex and select `$dev`. If it does not appear, start a fresh session and check the installation path. Explicit invocation is the clearest way to request this workflow. Automatic selection depends on the host and prompt.

## What to ask

| Prompt | Expected approach |
| --- | --- |
| `$dev Fix the typo in the help text.` | Check the changed help output. |
| [Fix a regression](examples/bug-fix.md) | Reproduce, add a regression test, retry the original input. |
| [Add an option](examples/feature.md) | Check one public behavior at a time. |
| [Plan a refactor](examples/refactoring.md) | Identify invariants and callers, then stop at the plan. |
| [Review an export](examples/code-review.md) | Try a cross-team counterexample and report evidence. |
| `$dev Reduce peak memory for the import job.` | Measure a baseline, compare the same workload and verify results. |

When important choices depend on each other, `$dev` can use an existing `$grill-me` installation. Without it, the skill asks focused questions itself. No interview package is bundled. See [optional integration and customization](docs/customization.md).

## Boundaries

This is guidance for a model. Routing can vary, tests can be unavailable, and a skill cannot enforce permissions. Keep destructive operations isolated and inspect the diff. A request to plan or review should leave the project unchanged. Publishing, pushing and deploying require separate authorization.

[Design principles](docs/philosophy.md) · [Credits to Matt Pocock and poteto](docs/inspirations.md) · [Contributing and checks](CONTRIBUTING.md)
