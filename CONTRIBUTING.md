# Contributing

Start with a task that went wrong. Share a minimal prompt, what the skill chose, what you expected, the Codex surface and whether an interview skill was available. Use synthetic examples and remove private repository details and credentials.

## Local checks

Use Python 3.9+ and an isolated environment. Run these commands from the repository root on macOS or Linux.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tests/requirements.txt
.venv/bin/python tests/validate-skills.py
```

On Windows, use `.venv\Scripts\python.exe` for the last two commands. PyYAML is a test dependency only. Installation tests create temporary homes and projects. The suite checks metadata, guide links, installation boundaries and the deliberate sample defects. It makes no model calls.

## Changing behavior

1. Try the smallest relevant [scenario](tests/scenarios/README.md) in a fresh directory and record what happened.
2. Make the narrowest instruction change that addresses it. Keep conditional detail in the relevant guide.
3. Retry the scenario and one neighboring case that should behave differently. Capture observed results and any untested assumptions.
4. Keep the English and Chinese READMEs aligned if installation or user-facing behavior changes. Include attribution for new external material.

Keep real credentials and private data out of fixtures. Do not repair the intentional defects in the original samples. Their purpose is to make the behavior checks reproducible.
