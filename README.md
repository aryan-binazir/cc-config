# cc-config

A common place for skills and other shareable agent configuration used across
Codex, Claude, Cursor, and related tools.

Begin machine setup in [dotfiles](https://github.com/aryan-binazir/dotfiles/blob/main/docs/bootstrap.md).
`global/AGENTS.md` holds shared instructions. The root [AGENTS.md](AGENTS.md)
covers this repo and the checks for installed links and hooks.

After initializing the intended apps, use `sync_skills --check` to inspect
default instruction paths. Check the skipped apps too. Ar resolves conflicts
and runs `sync_skills --instructions-only` to create missing links offline.
Ar runs `sync_skills` separately to download and link skills.

[From idea to merge](WORKFLOW.md) covers planning, running a ticket queue,
choosing verification skills and reviewing drafts.

## Hooks

[`agent-hooks/`](agent-hooks/README.md) is one Go binary that enforces agent
guardrails as `PreToolUse`/`PostToolUse` hooks in Claude Code, Codex, and the
Antigravity CLI. It blocks agents from launching agy, and it enforces draft
and assigned PRs, safe merges, commit-message and PR-title format, and no
secrets, production pushes, or destructive git. Ar runs `make -C agent-hooks install` to build it
at `~/.local/bin/agent-hooks` and wire it into `~/.claude/settings.json`,
`~/.codex/hooks.json`, and `~/.gemini/config/hooks.json`. Codex then needs the
new entries approved in `/hooks`.

`hooks/block-agy.pi.ts` is a pi extension that runs the block-agy check through
`agent-hooks pre --only=block-agy`.

Ar registers the Pi extension separately, then follows
`~/repos/dotfiles/docs/agent-policy.md` to check protections after installation.
