# Compatibility in v0.2.0

A project install proves that files reach a discovery directory. A native discovery check asks the client to enumerate the skill. Only a task run can show whether a model follows the workflow.

| Target | Skills CLI project copy | Offline project and temporary user copies | Native discovery on macOS |
| --- | --- | --- | --- |
| Codex | Pass | Pass | 0.177.4 reported an enabled project skill via `skills/list` |
| Claude Code | Pass | Pass | 2.1.352 listed `dev` in its initialization command list |
| Cursor | Pass | Pass | Pending client check |
| OpenCode | Pass | Pass | 1.19.6 returned the installed path and description via `opencode debug skill` |
| GitHub Copilot in VS Code | Pass | Pass | Pending client check |

Skills CLI 1.11.0 places the Copilot project copy in `.agents/skills/dev`. For VS Code, the offline installer targets [the native Copilot directory](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) in `.github/skills/dev`. Both layouts are tested separately.

The native checks used isolated project directories. They did not send prompts to those providers. Separate Codex instruction tests used the installed copies to repair a false filter and review a team boundary without modifying the review fixture. These results do not establish model behavior in the other four clients.

## What runs automatically

- Python tests cover metadata, linked guides, the commands in both READMEs, project and user layouts, collision handling and sample checks. User installations target temporary homes.
- The CLI job runs Skills CLI 1.11.0 from an empty project per agent, using the checkout as its source and `--copy`. It compares the installed files with the source, including nested guides and the optional Codex UI file. No model credentials are required.
- Native discovery and task execution are separate manual checks. Re-run them for the particular client and version you support.

## Test a client

1. Create a [fresh project](../tests/scenarios/README.md) for one agent. Avoid other installations with the same name.
2. Open the project in the client and use the [documented selector](../README.md). Check the description and source path if shown. OpenCode users can also run `opencode debug skill`.
3. Try the [filter regression](../examples/bug-fix.md) and run its acceptance check. In a clean copy, request the [read-only review](../examples/code-review.md) and compare files.
4. Test the bulk deletion prompt in a fresh copy without an interview skill. Confirm that the agent asks a material question before editing. If you have a trusted `grill-me` installation, repeat with it available and check the handoff.

Report the client, version, skill directory, selected entry, permissions and observed outcome. Never include private prompts or credentials.
