# Changelog

## v0.2.0

- Use one portable `dev` skill in Codex, Claude Code, Cursor, OpenCode and GitHub Copilot in VS Code. Keep client-specific syntax in the guides and Codex UI metadata.
- Resolve the optional `grill-me` interview through the host. Ask directly if it is unavailable.
- Add `--agent` to the offline installer for project and personal installations. Keep the existing Codex default and refuse overwrites.
- Exercise five real Skills CLI installation targets in CI. Document [native discovery checks and limitations](docs/compatibility.md).

**Upgrading from v0.1** — Existing copies stay in place. Follow the [update guide](docs/customization.md) to replace an installation deliberately. Codex users can keep invoking `$dev`.
