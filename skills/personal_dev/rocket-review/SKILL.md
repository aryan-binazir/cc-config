---
name: rocket-review
description: "Run the final branch review loop via rocket-review [PROFILE] or on request. Ensure a PR, patch accepted findings and post one summary."
---

Stop and report on any failed prerequisite. Keep `_scratch` local unless explicitly requested. Finish at the summary without merging.

## Prepare

1. Resolve `<rocket-dir>` from `../rocket` beside this skill's real directory. Run `uv run --script "<rocket-dir>/scripts/resolve_config.py"` as sole config source. Select literal profile or `defaults.review_profile`. If reviewer shares your provider, select the other provider from `review_profiles`. Resolve selection with `--review-profile <name>`. Stop on missing profile.
2. Confirm named branch, `git status -sb`, `gh auth status`, configured runners on PATH with noninteractive auth and repo workflow rules. Stop and ask about unrelated, ambiguous or unready work before committing ready changes per conventions. Push before PR resolution. After every push require upstream matching HEAD.
3. Supply the spec directly in priority order — resolved Linear/Jira ID, full ticket URL, supplied Markdown path contents, verbatim fallback text. Ask if unreliable.
4. Resolve PR number, URL and matching head noninteractively. If absent create a draft assigned to yourself with explicit head, remote/fork choices and repo-compliant title/body. Require consistent branch prefixes when they determine title. Use `pr` with spec, landed changes and actual validation. Verify created head. Attach each screenshot via `--attach` on create/edit.
5. Scan comments for `<summary><summary_title></summary>`. If present run only the sandbox step below and report `review already complete`. Only user deletion permits another review.

## Review

Read [review details](../rocket/references/rocket-review-details.md) from the real directory for runner commands, prompts, recovery, diary and reports. Start a fresh diary.

Run reviewers sequentially. Each round reviews pushed HEAD. Validate every finding against spec and reachable code before deciding the entire batch.

- Block broken goals or acceptance, realistic incorrect in-scope behavior and credible security, data loss/corruption or required-path concurrency failures. Treat speculative edges, hardening, maintainability, simplification, excess-scale performance and out-of-scope improvements as non-blocking.
- Patch validated improvements minimally, preferring deletion or narrowing. Patch non-blockers only when small and clearly better. Give one-line reasons for declined follow-ups. Compare `git diff --shortstat <base>` each round and cut growth first.
- Push real fixes in one follow-up commit per round. Amend only on request. Record dispositions and exact verdict in diary. After two disputed rounds record `[open: blocker]` with both sides.
- Close that reviewer on either approval even after fixes. Also stop looping on unchanged HEAD, only Low/Uncertain findings or `max_rounds` (extend to 5 while Critical/High security, auth, data-loss or concurrency issues await a clean round). Repeat only after `NEEDS FIXES` with fixes pushed. Classify remaining open findings.

## Finish

1. Run `comment-reaper` against base. Commit, push and record any reshaping as post-round changes.
2. Run `verify-sandbox` unless already run for this PR.
3. Post exactly one diary-derived summary comment and report per review details.
