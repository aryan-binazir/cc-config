---
name: auto-implementer
description: "Delegate one defined change for a reviewed PR in one hour."
disable-model-invocation: true
---

Choose a worker with `--list`. Write a self-contained `_scratch/implementer/<slug>.md` with Goal, Evidence (file:line), Scope (owned files, nearby branches), Shape (design), Allowed fixes or None, and checkable Acceptance. Append [AUTONOMY.md](AUTONOMY.md).

```bash
uv run "<skill-dir>/scripts/delegate.py" --worker <name> --worktree --timeout-ms 3600000 --prompt-file <absolute-path>
```

On `timed_out` resume remaining progress-file steps with the same `--cwd`. Judge the diff yourself. Rebase and check the gate. Merge only when authorized and green.
