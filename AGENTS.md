# cc-config

This repo is Ar's live agent configuration. An edit here takes effect in every agent session on the machine the moment it is saved, so treat each change as a deploy.

## Live files

- `global/AGENTS.md`: the global instructions for every agent and every project, linked from `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, and `~/.pi/agent/AGENTS.md`. Instructions about this repo belong in this file instead.
- `settings.json`: linked from `~/.claude/settings.json`. `/model` and `/config` rewrite it, so a diff there is usually the harness, and is committed only when Ar asks.
- `skills/personal_dev/`: Ar's own skills, linked by name into `~/.claude/skills/`, `~/.codex/skills/`, and `~/.pi/agent/skills/`. Write and edit them with the `writing-for-agents` skill.
- `skills/sym_linked/`: gitignored links to skills from other repos, which are edited in those repos.
- `agent-hooks/`: the guardrail hook binary; its README covers install and wiring.

## Verify

- `make -C agent-hooks check` for any change under `agent-hooks/`.
- `python3 -m unittest discover tests` for any change to a skill.
