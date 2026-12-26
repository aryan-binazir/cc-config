---
name: rocket-review
description: Independently review a branch or PR, fix findings and update its review summary.
---

## Resume

Resolve `../rocket` from this skill’s real directory. Run `uv run --script "<rocket-dir>/scripts/resolve_config.py"`. Use the requested profile or `defaults.review_profile`, switching to the other provider for independence. Resolve with `--review-profile <name>`. Require configured reviewers, authenticated runners and a named branch. Stop on unrelated or ambiguous work.

Resolve the ticket, spec or task and match the PR by head repo and branch. Read [review details](../rocket/references/rocket-review-details.md). Reuse your own summary only for the same profile, scope and base. Skip review only with a clean checkout at the PR head, every reviewer’s `APPROVE` and passing verification on that exact SHA, and no blockers.

## Prepare each revision

1. Fetch the PR base (default `origin/main`). Run `comment-reaper` against it. Commit scoped changes per repo rules and rebase onto the latest base.
2. Trace the full PR diff through shared code to affected flows and invariants. Find the relevant project verification skills and checks.
   - For TLA+, apply these formal verification steps only during production releases. When verified code changes, compare each affected model and harness with the implementation. Update them in this PR where needed. Explain why unchanged models still match. Never weaken a property to pass.
   - If the repo uses formal verification or the user requests it, use `maintain-formal-verification-skill` for accumulated drift and recommend `create-formal-verification-skill` for uncovered high-risk invariants.
   - Run mandatory repo checks and follow project skills. Where both targets exist, run `make check` plus affected integration checks on PRs. Reserve `make check-release` and all TLA+ checks for production. Repeat preparation after edits.
   - Prefer project-specific live checks. Exercise uncovered behavior directly, using `verify-sandbox` for isolated services when needed.
   - Reuse equivalent evidence for the same revision. Record evidence by tested SHA. Missing or failed required checks block readiness.
3. Push with upstream, using `--force-with-lease` only for your own rebased branch. Write the body with `pr`. Preserve author edits.
4. For visual changes, follow [show-me](../../sym_linked/show-me/SKILL.md)’s presentation guidance in `## Evidence`. Capture the real app. Prefer before/after screenshots for layout or a short demo video for interactions. Embed sanitized media (`--attach` per file where supported). If capture or upload fails, explain and include execution output.
5. Create a draft per repo rules with explicit head and base or update the existing PR. Verify uploads and matching local, upstream and PR heads.

## Review

Run configured reviewers sequentially on the pushed SHA alongside CI. Review the full diff. When a previous review covers an ancestor under the same scope, base and profile, focus on the delta, prior findings and affected paths.

Validate findings against the spec and reachable code. Block unmet goals, regressions and credible security, data-loss or concurrency risks. Explain dismissals. Batch minimal fixes in one commit per round. Repeat preparation and review for every changed head, including conditional fixes.

Stop on unanimous `APPROVE`, no progress or `max_rounds` (up to five for critical security, auth, data or concurrency issues). Mark unresolved blockers and any unapproved or unverified head `[open: blocker]`. Update the PR summary and report. Never merge.
