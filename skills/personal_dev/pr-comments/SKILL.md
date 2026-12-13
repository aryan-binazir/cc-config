---
name: pr-comments
description: "Fetch and discuss active PR comments and unresolved review threads as a stable numbered checklist."
---

Run `uv run --script "<skill-dir>/scripts/pr_comments.py"` (optional `--pr <number>`). Show output verbatim through `Pick a number to discuss.` Relay `error` and `hint` on failure.

1. Append `show <n>` for full text. Discuss before editing.
2. Record agreement via `resolve <n> accepted|rejected|deferred [note...]` then make agreed changes only.
3. Save reusable lessons in `_scratch/_agent_notes/<topic>.md`.

`--json` shows persistent numbering and decisions. Outdated threads stay tagged. Edits reopen items.
