---
name: call-cursor
description: "Consult Cursor/Composer (cursor-agent) headlessly on request for a second opinion, critique or independent read."
---

Give `PROMPT` the full question, files, repo context and output format.

```bash
bash "<skill-dir>/scripts/call.sh" "$PROMPT"
```

Use only this launcher. In T3 Code request host execution scoped to this launcher alone. Require Cursor sandbox and Auto-review. Stop and report if unavailable. Inspect with `--resolve --pretty`. Wait through silence until `timeout_ms`.

Override `--model` per request for this call only. Effort lives in the ID. Grok always means `grok-4.7-xhigh` unless explicitly requesting `grok-4.7-xhigh-fast`. Resolve other bare families via `cursor-agent --list-models` and pass exact IDs.
