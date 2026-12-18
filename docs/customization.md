# Customize an installation

## Optional interview skill

A single missing fact can be asked directly. For linked decisions, just-dev looks for an available `grill-me` skill in the host's list. It follows that installation's interview and confirmation rules. A standalone local variant may behave differently from Matt Pocock's distribution.

To use [Matt Pocock's skills](https://github.com/mattpocock/skills), follow the upstream instructions. Check the selected version's dependencies. The [grill-me entry](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md) can delegate to [grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md). Install both when required. If the interview skill or its helper is missing, just-dev asks one material question at a time. No installation or download happens during a task.

## Host integration

The shared entry point uses the skill name and relative guide paths. Command prefixes belong to the client. Only [agents/openai.yaml](../skills/dev/agents/openai.yaml) carries Codex display metadata. Other clients can use the skill without reading that file. If your client cannot load a helper or run a command, the workflow should disclose the gap.

Several agents search the same project directory. A single shared installation is sufficient. Check for a second copy in your personal or legacy skill directories if your picker shows duplicate entries. Some clients also read other agents’ directories.

## Local conventions

Put repository-specific build commands, terminology and data restrictions in the project's existing instructions. For example, tell the agent which command exercises the actual CLI and which test database is disposable. Keep these facts close to the code.

For a fork, adjust the route table in [SKILL.md](../skills/dev/SKILL.md). Keep each conditional guide inside the skill directory, link it from the entry point and add a scenario that would catch a poor routing decision. Changing the display name alone does not change the invocation name.

## Updating or removing a copy

The offline installer copies files once. Compare your installed folder with the new release and preserve local edits. Move your old copy outside skill discovery directories before reinstalling. To uninstall a manual copy, remove only the `dev` directory at the [installation path for your agent](../README.md), after checking its contents. Leave other skills and shared configuration in place. For a CLI-managed installation use the [Skills CLI](https://github.com/vercel-labs/skills) that installed it.
