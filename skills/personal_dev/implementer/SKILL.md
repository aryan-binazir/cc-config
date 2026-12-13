---
name: implementer
description: "Delegate implementation, analysis or review to a configured worker."
disable-model-invocation: true
---

Write `_scratch/implementer/<task>.md` with one behavioral goal, constraints, repo/files, exclusions, checks to report and acceptance criteria. Workers see no chat. Split multiple goals, independent surfaces or prompts over ~5 KB into sequential handoffs in one checkout, inspecting each before continuing.

```bash
uv run "<skill-dir>/../lead/scripts/delegate.py" --worker <name> --prompt-file <file> [--worktree] [--subagents N]
```

Choose by `--list`. Fan independent parts within a goal out via `--subagents N`. Parallel workers each need `--worktree` from HEAD, so commit prerequisites first. Background runs over a couple minutes. Let the script manage timeouts. For wrapper subagents use the cheapest model to run the exact command and return verbatim JSON.

Inspect `summary`, `summary_source`, `diff_stat` and relevant files. For failures or missing/inconsistent summaries search `report_file` for errors, tests or tail. Assess last progress on timeout. On `ok: false` surface the exact error and stop for user direction.

Verify acceptance independently of `completed`. Resume gaps in the same cwd/worktree with only failed criteria, file:line, errors and constraints. You own integration and final checks.

Delegate independent review of risky diffs with task context. Request findings only on bugs, regressions, missing tests, security and requirements mismatches, each with severity, file:line, failure mode and fix direction. If clear, request explicit confirmation and residual test gaps. Apply fixes separately.
