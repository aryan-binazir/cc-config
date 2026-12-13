# Reviewer execution

Use the configured command exactly. Pass `--model` to each runner, Claude `--effort`, Codex `-c model_reasoning_effort="<reasoning_effort>"` and Cursor wrapper `--timeout-ms` as configured. Stop on misplaced effort or missing Cursor Auto-review. Resolve the real `call-cursor` directory.

```bash
claude --permission-mode auto -p "$PROMPT"
codex --sandbox read-only --ask-for-approval on-request -c approvals_reviewer=auto_review exec "$PROMPT" < /dev/null
bash "<call-cursor-skill-dir>/scripts/call.sh" "$PROMPT"
```

## Prompt

Include reviewer name, configured slash command, absolute repo path, branch, PR number/URL and full spec every round.

> Preserve source and Git state. Verify in isolated temp files. Report findings only. Judge Goal, Accepted scope, Assumptions and Validation approach, respecting Out of scope. First assess necessity and simplicity against repo patterns, helpers and integration points, then correctness. Include non-blocking edges and hardening even alongside approval.
>
> Cite file:line under `## Critical`, `## High`, `## Low`, `## Uncertain`. End `## Verdict` with one standalone token — `APPROVE` (as-is), `APPROVE WITH FIXES` (after listed fixes) or `NEEDS FIXES` (another round).

Round 1 requests exhaustive discovery across the pushed branch. Later rounds include all previous outputs, dispositions, patch hashes and summaries. Ask to confirm fixes, revisit skipped/open items and check changes since last round for regressions. Replace `/code-review-ar` with `/code-review-ar single` for those prompts only.

## Wait and recover

Timestamp launch. Wait through log noise until exit or resolved `timeout_ms`, preferably blocking, otherwise subtract elapsed time. Capture all output and extract the final structured review after exit.

Preserve ranking and severity. Map freeform P0 → Critical, P1 → High, P2/P3 → Low, unclear → Uncertain. Uppercase the last nonempty `## Verdict` line and trim whitespace and trailing punctuation. Record that token exactly. Only the two approval tokens approve. Never infer a verdict.

Classify early cancellation as `premature abort`, budget exhaustion as `timeout`, nonzero exit as `process failure` and missing structure without parseable findings or missing verdict as `malformed output`. Recover completed reviews from output/transcripts. Clarify malformed or missing verdict once from existing findings. Retry only incomplete reviews once with identical prompt and pushed state, within the same round. If unresolved log and report raw output, exact failure and elapsed time per attempt, then stop.

## Diary

Overwrite `_scratch/_reviews/<diary_name>_<branch-safe>.md` (replace `/` with `-` only in filename). Update after every round. Every artifact preserves every reviewer/round verdict separately, without aggregate verdicts.

```md
# Rocket Review: <branch>
## Review Ledger
- <reviewer> - `<exact verdict>` - round <n>

## <reviewer> Round <n>
### Verdict: <exact verdict>
### Critical
- [file:line] - <finding> [patched] (commit <hash>)
### High
- [file:line] - <finding> [skipped: reason]
### Low
- [file:line] - <finding> [open: non-blocking]
### Uncertain
- (none)
```

Keep rounds self-contained. Also allow `[skipped: not actionable]` and `[open: blocker]`. Identify patch-induced issues. Use `- (none)` for empty groups.

For later patches or blockers append `## Post-Review Branch State` with `### Post-Round Patches` and `### Unresolved Blockers`. Keep final-round fixes marked patched in their round and separately record each later fix with location, description, hash, validation and `[patched after <reviewer> round <n>; not re-reviewed]`. Verdicts cover only reviewed code.

## Publish

Require ledger entries for every configured reviewer before claiming completion. Use `gh pr comment` with only diary evidence, closed details and exact statuses and severity headings.

```md
<details>
<summary><summary_title></summary>

**Profile:** <profile>
**Rounds:** <count>
**Review ledger:**
<copy ledger>

**Unresolved blockers:** <list or None>
**Post-round branch state:** <patches, unchanged verdicts and re-review status>

### <configured reviewer>
#### <severity>
- [file:line] - <finding> <status>

</details>
```

## Final chat report

Number PRs in task order, even one. For each give repo, PR number/URL, full ledger, blockers and each later patch with reviewer, round, commit and re-review status. Claim approval of fixes only after re-review. Optionally summarize implementation or tests.
