---
name: rocket
description: "Ship a ticket or task test-first through critique, review and PR monitoring. Merge on lift-off."
disable-model-invocation: true
---

`$rocket [gpt] [lift-off] <task>` defaults to `claude`. A configured tracker key/URL defines tracked work. Otherwise use request and conversation. `lift-off` anytime authorizes readying and merging through the gate.

Run `uv run --script "<skill-dir>/scripts/resolve_config.py" <claude|gpt>`. Use only its output. Stop on failure or unavailable configured runner/model.

## Resume

Read task and repo guidance. Report entry step and completed steps. Resume at first missing result using current branch and checkout after setup.

- Fresh → 1. Existing work on default branch → `git switch -c <branch>` first.
- Feature work without PR → finish test-first then 5.
- PR without Rocket Review summary → 6.
- Reviewed PR → 7. Verify and flag later commits as unreviewed.

## 1. Checkout

Route via minimal configured tracker lookup or task context. Before full issue read, briefing, exploration or planning, make setup the first mutation.

```bash
uv run --script "<skill-dir>/scripts/ensure_branch.py" \
  --repo <absolute-path> --ticket-key <key> --checkout-mode <configured-mode> \
  --base-branch main [--branch-name <branch>]
```

Honor explicit branch exactly. Otherwise omit branch flag for tickets (`amb/<issue-key>`). For unticketed work pass `NO-TICKET-<TASK-SLUG>` as key and `amb/<task-slug>` as branch (short kebab-case).

Require `ok: true`, matching `checkout_mode`, expected `branch` and clean `checkout_path` on that branch. Stop and ask on mismatch, failure, collision, unavailable main or branch occupied elsewhere in branch mode. Report mode, branch and absolute path. Use that path throughout, including delegates.

Read full spec, instructions, code, tests, docs and Git state until behavior, boundaries and validation are clear.

## 2. Align

State problem, outcome, scope and constraints. Await confirmation/correction unless already settled. Ask only unresolved material questions about acceptance, scope, visible behavior, API/data contracts, public test seam or irreversible architecture. Ask individually up to three, then flag unreadiness and batch remaining questions. State reversible assumptions and obvious seams.

Proceed autonomously, stating decisions. Ask via question tool with PR link, blocker and recommended option first for impossible proof, unfixable gate, obsolete PR, closure or action affecting data, production, outside resources or another branch.

## 3. Critique

Plan behavior, affected areas, seams, red-green slices and verification. Send full task, plan, repo path and rules to the configured read-only critic via matching `call-claude`, `call-codex` or `call-cursor`. Pass configured `--model`, `--effort`, `--reasoning-effort` and `--timeout-ms` where present.

Ask in order what to cut, simpler repo-native options, outside dependencies and remaining risks. Run baselines and tests concurrently. Await full critique, weigh every point and state decisions. Repeat only on failure or request.

## 4. Implement

Read and follow `tdd` within scope using step 2's seam decision. Always write failing tests before production changes. Capture visible frontend before/after screenshots when possible.

## 5. Verify and push

Run targeted tests and required checks. Use `verify-sandbox` where real services prove behavior best. Fix relevant failures and disclose others. Confirm branch, commit per rules, fetch and rebase on `origin/main`. Revalidate if base moved. Push with upstream to `origin/<resolved-branch>` and verify upstream equals HEAD.

## 6. Review

Run `rocket-review` with `review_profile.name`, spec and screenshots. Hold merge for any `[open: blocker]` and lead the report with it.

## 7. Babysit

Follow `babysit-pr` through green checks, bot window and comments. Keep draft unless `lift-off`. With authorization ready and merge through the gate. Hold for user confirmation if assumptions changed visible behavior or scope.

For tickets run `context-sync`. Report post-alignment assumptions first, checkout, branch, PR URL, behavior, commits, proof/screenshots, review ledger, monitoring outcome and caveats. End with merge commit or open state.
