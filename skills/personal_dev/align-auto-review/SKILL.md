---
name: align-auto-review
description: "Compare, add, remove or sync Auto-review rules across Claude Code, Codex and Cursor."
disable-model-invocation: true
---

Parse all inputs before editing. Missing means no local override. Report activation separately and change it only on request.

- Claude `~/.claude/settings.json` → `autoMode`. Inspect `permissions.ask` and `permissions.deny`. Keep `"$defaults"` in every customized list, including new ones.
- Codex `~/.codex/config.toml` → `[auto_review].policy`. Inspect `approvals_reviewer` and `approval_policy`. Ignore `.rules`. First override replaces defaults. Copy the verified current official default verbatim before a delimited local section.
- Cursor `~/.cursor/cli-config.json` → `approvalMode`. In `~/.cursor/permissions.json` edit only `autoRun.allow_instructions` and `autoRun.block_instructions`, which augment defaults. Ignore `permissions.allow` and `permissions.deny`.

Compare user intent excluding defaults. Grade each mapping `exact`, `approximate` or `no native equivalent`. Apply requested changes natively, preserving strength (allow, advisory block, mandatory prompt, hard deny). Stop on malformed input, unverifiable defaults, conflict, ambiguity or weakening.

Validate JSON/JSONC and TOML, reread and compare. Say `already aligned` if unchanged and aligned. Otherwise report intents and grades, exact edits per tool, unmappable restrictions and activation.
