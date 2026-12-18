# just-dev

[简体中文](README.zh-CN.md) · [Try the sample](tests/scenarios/README.md) · [Workflows](docs/workflows.md) · [v0.2.0](CHANGELOG.md) · [MIT](LICENSE)

**One skill. Five coding agents. A workflow that fits the task.**

Tell your agent the outcome you want. A broken filter calls for a failing test. Bulk deletion across teams starts with a question about permissions. A review ends with evidence and leaves the code alone.

## Choose your agent

The same [dev skill](skills/dev/SKILL.md) runs from a small set of Markdown files. Each client has its own way to select it. Use the picker if typing the shortcut does not select the skill.

| Client and official guide | Select the skill | Offline project directory | Offline user directory |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `$dev` | `.agents/skills/dev` | `~/.agents/skills/dev` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/dev` | `.claude/skills/dev` | `~/.claude/skills/dev` |
| [Cursor](https://cursor.com/docs/context/skills) | Type `/`, select `dev` | `.agents/skills/dev` | `~/.cursor/skills/dev` |
| [OpenCode](https://opencode.ai/docs/skills/) | `@dev` | `.agents/skills/dev` | `~/.config/opencode/skills/dev` |
| [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) | Type `/`, select `dev` | `.github/skills/dev` | `~/.copilot/skills/dev` |

## Install in a project

Run **one** line from the target project with the [Skills CLI](https://github.com/vercel-labs/skills). It needs Node.js and network access. Check for an existing `dev` skill first. Skills CLI 1.11.0 uses `.agents/skills/dev` for every target below except Claude Code. Install only once per shared path.

```sh
npx skills add AlfieLyu6/just-dev --skill dev -a codex
npx skills add AlfieLyu6/just-dev --skill dev -a claude-code
npx skills add AlfieLyu6/just-dev --skill dev -a cursor
npx skills add AlfieLyu6/just-dev --skill dev -a opencode
npx skills add AlfieLyu6/just-dev --skill dev -a github-copilot
```

**VS Code Copilot** — If the shared copy is missing from the picker, use the offline installer with `--agent github-copilot` for the [native project location](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) in `.github/skills/dev`. Avoid keeping two visible copies.

For an offline install, download the repository and run the following from its root with Python 3.9+. Replace the target path and choose the same agent ID as above.

```sh
python3 scripts/install.py --project /path/to/project --agent claude-code
```

For a personal copy, use `--user` **instead of** `--project DIR`. The offline installer refuses to overwrite an existing destination. Omitting `--agent` preserves the v0.1 Codex default. OpenCode respects `XDG_CONFIG_HOME` for personal installs. See [updating and removing a copy](docs/customization.md).

## Try it

Start a fresh session in the target directory. Pick `dev` and describe the task. Here is the same [sample regression](examples/bug-fix.md) in three clients.

```text
$dev Fix --active no. With no flag, the CLI should return all tasks.
/dev Fix --active no. With no flag, the CLI should return all tasks.
@dev Fix --active no. With no flag, the CLI should return all tasks.
```

The [sample CLI](tests/scenarios/tasks.py) returns four IDs for an explicit false. The acceptance check exercises the real command and distinguishes all three cases.

| Flag | Before | Expected after |
| --- | --- | --- |
| `--active no` | 1, 2, 3, 4 | **2, 4** |
| `--active yes` | 1, 3 | 1, 3 |
| omitted | 1, 2, 3, 4 | 1, 2, 3, 4 |

Try [adding a feature](examples/feature.md), [planning a refactor](examples/refactoring.md) or [reviewing an export](examples/code-review.md). For linked decisions, just-dev uses the host's available `grill-me` skill or asks focused questions itself. No interview package is bundled.

## What we verify

[Compatibility checks](docs/compatibility.md) cover installation for five targets and distinguish native discovery from model behavior. Routing and tool access depend on the client, version and permissions. Keep destructive tests isolated and inspect the diff. Invoking the skill does not authorize pushing, publishing or deployment.

[Design principles](docs/philosophy.md) · [Credits to Matt Pocock and poteto](docs/inspirations.md) · [Contributing](CONTRIBUTING.md)
