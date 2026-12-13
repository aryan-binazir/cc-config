---
name: call-claude
description: "Consult Claude Code headlessly on request for a second opinion, critique or independent read."
---

Give `PROMPT` the full question, files, repo context and output format.

```bash
uv run --script "<skill-dir>/scripts/call.py" "$PROMPT"
```

Use the Auto-mode wrapper. Inspect with `--resolve --pretty`. Override `--model` or `--effort` per explicit request only, per call. Wait through silence until `timeout_ms`.
