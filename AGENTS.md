# cc-config

This repo is Ar's live agent configuration. An edit here takes effect in every agent session on the machine the moment it is saved, so treat each change as a deploy.

For machine setup, agent upgrades or changes to review rules, follow `~/repos/dotfiles/docs/agent-policy.md`. Ar runs all installers that write protected settings, including hook setup.

## Live files

- `global/AGENTS.md`: the global instructions for every agent and every project. Instructions about this repo belong in this file instead. Each agent reads it through one symlink:

  | Agent | Link |
  |---|---|
  | Claude Code | `~/.claude/CLAUDE.md` |
  | Codex | `~/.codex/AGENTS.md` |
  | Pi | `~/.pi/agent/AGENTS.md` |
  | Antigravity (`agy`) | `~/.gemini/AGENTS.md` |

  Agents move these paths between releases, so when work touches instructions or links, confirm each path against that agent's current docs or installed code and update this table. One link per agent keeps the rules loading once.
- `settings.json`: check whether `~/.claude/settings.json` links here before treating it as live. `/model` and `/config` rewrite it, so a diff there is usually the harness, and is committed only when Ar asks.
- `skills/personal_dev/`: Ar's own skills, linked by name into `~/.claude/skills/`, `~/.codex/skills/`, and `~/.pi/agent/skills/`. Write and edit them with the `writing-for-agents` skill.
- `skills/sym_linked/`: gitignored links to skills from other repos, which are edited in those repos.
- `agent-hooks/`: the guardrail hook binary; its README covers install and wiring.

## Wiring check

Before work here, confirm the repo is wired in. For each gap, hand Ar the exact command to run (`sync_skills` fixes instruction and skill links); the wiring is Ar's to change.

- **Instructions:** every link in the table above resolves to `global/AGENTS.md`.
- **Hooks:** `~/.local/bin/agent-hooks` exists, is no older than the last change under `agent-hooks/`, and `~/.claude/settings.json`, `~/.codex/hooks.json`, and `~/.gemini/config/hooks.json` each reference it, and `~/.pi/agent/settings.json` lists `hooks/block-agy.pi.ts` in `extensions`. The fix is `make -C agent-hooks install`, then `/hooks` in Codex to approve the entries.
- **Skills:** every `skills/personal_dev/<name>` has a link in each of the three skill folders, and none of those links dangles.

## Verify

- `make -C agent-hooks check` for any change under `agent-hooks/`.
- `uv run --no-project --python '>=3.11' --with pyyaml python -m unittest discover tests` for any change to a skill.
