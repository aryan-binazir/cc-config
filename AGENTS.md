# cc-config

This repo is Ar's live agent configuration. An edit here takes effect in every agent session on the machine the moment it is saved, so treat each change as a deploy.

For machine setup, agent upgrades or changes to review rules, follow `~/repos/dotfiles/docs/agent-policy.md`. Ar runs all installers that write protected settings, including hook setup.

Before work here, run `python3 scripts/check_wiring.py`. Report every gap and its fix to Ar. Only Ar repairs wiring.

## Live files

- `global/AGENTS.md`: shared across projects. Keep repo rules here. When changing instruction links, verify one path per agent against installed code or current docs.
- `settings.json`: check whether `~/.claude/settings.json` links here before treating it as live. `/model` and `/config` rewrite it, so a diff there is usually the harness, and is committed only when Ar asks.
- `skills/personal_dev/`: Edit Ar's skills with `writing-for-agents`.
- `skills/sym_linked/`: gitignored links to skills from other repos, which are edited in those repos.
- `agent-hooks/`: the guardrail hook binary; its README covers install and wiring.

## Verify

- `make -C agent-hooks check` for any change under `agent-hooks/`.
- `uv run --no-project --python '>=3.11' --with pyyaml python -m unittest discover tests` for any change to a skill.
