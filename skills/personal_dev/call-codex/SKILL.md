---
name: call-codex
description: "Consult Codex headlessly on request for a second opinion, critique or independent read."
---

Give `PROMPT` the full question, files, repo context and output format.

```bash
uv run --script "<skill-dir>/scripts/call.py" "$PROMPT"
```

Use the workspace-write Auto-review wrapper. Inspect with `--resolve --pretty`. Override `--model` or `--reasoning-effort` per explicit request only, per call. Wait through silence until `timeout_ms`.
