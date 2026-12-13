---
name: add-auto-policy
description: "Add one approve or deny rule to Claude Code and Codex. Use align-auto-review for broader changes."
disable-model-invocation: true
---

1. Require one unambiguous action and outcome. Parse both configs first. Preserve unrelated settings and stricter rules. Skip equivalent or broader rules of equal strength. If both cover it, report `already present`.
2. Add only missing intent, narrowly in prose.
   - `~/.claude/settings.json` → `autoMode.allow` or `autoMode.hard_deny`. Start new lists with `"$defaults"`. Preserve existing sentinel choices.
   - `~/.codex/config.toml` → append to `[auto_review].policy`. Use `Outcome rule: allow ...` or `Outcome rule: deny ... regardless of user authorization`. First override replaces defaults, so copy the verified current official default verbatim first.
3. Require explicit requests for `soft_deny` or overridable denials. Stop on conflict, weakening, malformed input or unverifiable defaults. Validate both JSON/JSONC and TOML before either write. Roll back both on write or reread failure.
4. Report exact additions, Claude `auto-mode config` and Codex `approval_policy`/`approvals_reviewer`. Leave `permissions`, `.rules` and activation unchanged.
