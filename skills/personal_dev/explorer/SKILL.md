---
name: explorer
description: "Delegate broad read-only codebase questions to the explore worker."
disable-model-invocation: true
---

Use native exploration for immediate answers. For handoffs or background research, write `_scratch/explorer/<topic>.md` with the question, why it matters, starting points and required evidence (file:line, calls, data flow). Workers see no chat.

```bash
uv run "<skill-dir>/../auto-implementer/scripts/delegate.py" --worker explore --prompt-file <file> [--subagents N]
```

Background broad runs. Read-only workers can share a checkout. Override configured width with 1 for focused questions or 3+ for subsystem maps. Let the script manage timeouts.

On `ok: false` report the exact error and stop. Check `summary_file` against requested evidence even if `completed`. Resume gaps. Cite that file in handoffs. JSON `summary` contains only the tail. Diagnose failures or suspicious results via `report_file`.
