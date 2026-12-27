# Reviewer execution

Run each reviewer directly with its configured model and effort. Stop on misplaced effort.

```bash
claude --permission-mode auto --model "$model" --effort "$effort" -p "$PROMPT"
codex --sandbox read-only --ask-for-approval on-request -c approvals_reviewer=auto_review --model "$model" -c "model_reasoning_effort=\"$reasoning_effort\"" exec "$PROMPT" < /dev/null
```

## Prompt

Include reviewer name, configured slash command, absolute repo path, branch, PR URL, base-to-head range with full SHAs and spec every round.

> Preserve source and Git state. Verify in isolated temp files. Report findings only. Judge Goal, Accepted scope, Assumptions and Validation approach, respecting Out of scope. First assess necessity and simplicity against repo patterns, helpers and integration points, then correctness. Include non-blocking edges and hardening even alongside approval.
>
> Cite file:line under `## Critical`, `## High`, `## Low`, `## Uncertain`. End `## Verdict` with one standalone token — `APPROVE` (as-is), `APPROVE WITH FIXES` (after listed fixes) or `NEEDS FIXES` (another round).

For incremental reviews use `/code-review-ar single` with the exact commit range, prior verdicts, dispositions and fix SHAs. Check fixes and regressions.

## Wait and recover

Wait through silence until exit or configured `timeout_ms`. Extract the final review.

Preserve severity (P0 → Critical, P1 → High, P2/P3 → Low, unclear → Uncertain). Read the final nonempty `## Verdict` line. Only `APPROVE` clears that SHA.

Recover completed reviews from transcripts. Clarify a missing verdict once. Retry incomplete reviews once on the same SHA with the same prompt. On failure stop and report the error and elapsed time.

## PR record

Maintain one collapsed PR comment under `<summary><summary_title></summary>`. Update it in place after each round. Preserve prior rounds. Include profile, scope, base SHA, each reviewer’s exact verdict and full reviewed SHA, findings with severity, location and disposition, fix SHAs, verification results with full tested SHA, and open blockers. Never carry approval to another SHA.

In chat link the record and summarize blockers, verdict and material risks.
