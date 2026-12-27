---
name: call-codex
description: Call Codex headlessly on request for a review, second opinion or any other task.
---

From Herdr or any shell, give `PROMPT` the task, repo path, context, expected output and any edits Ar explicitly requested.

```bash
uv run --script "<skill-dir>/scripts/call.py" "$PROMPT"
```

Uses workspace-write with Auto-review. Inspect defaults with `--resolve --pretty`. Override only as requested per call with `--model`, `--reasoning-effort` or `--timeout-ms`. Wait for exit or timeout.
