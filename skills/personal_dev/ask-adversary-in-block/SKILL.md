---
name: ask-adversary-in-block
description: "Replace routine clarification with one configured adversarial consultation."
disable-model-invocation: true
---

Run `uv run --script "<skill-dir>/scripts/resolve_config.py" [profile]`. Omit the profile unless requested. The example supplies defaults. A local file replaces it. Stop on failure. Use only the resolved route.

- `target` — T3 `delegate_task`, role `review`, exact `target`. Request a read-only consultation and wait for its verdict.
- `call_skill` — Read and run that wrapper with configured `--model`, `--timeout-ms` and Claude `--effort` or Codex `--reasoning-effort` (Cursor embeds effort).

Send one self-contained prompt with task, evidence, constraints and all questions, uncertainties, assumptions, edge cases and objections. Demand answers, missed questions, challenges and candid recommendations. On call failure ask the user the same block.

Decide independently, report adversary and decisions, then resume. Ask the user about remaining blockers, hard-to-reverse choices or behavior/scope changes.
