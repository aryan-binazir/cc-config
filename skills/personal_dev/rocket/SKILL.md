---
name: rocket
description: "Ship a ticket or task through independent review and PR monitoring. Merge on lift-off."
disable-model-invocation: true
---

`$rocket [gpt] [lift-off] <task>` defaults to `claude`. A configured tracker key/URL defines tracked work. Otherwise use request and conversation. `lift-off` anytime authorizes readying and merging through the gate.

Run `uv run --script "<skill-dir>/scripts/resolve_config.py" <claude|gpt>`. Use only its output. Stop on failure or a missing required runner/model.

## Resume

Resume at the first missing result. Keep existing work in its checkout, branching off default before edits. For an existing PR resume at step 5.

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

Resolve questions from the repo. Ask about remaining material decisions in one batch. State reversible assumptions and choose obvious public test boundaries. Ask before changing agreed scope or behavior, making irreversible decisions or touching live data, production or other branches.

## 3. Critique

For architectural, cross-system, ambiguous or hard-to-reverse work, send the task, plan, repo path and rules to the configured critic via `call-claude`, `call-codex` or `call-cursor` with configured model, effort and timeout. Request read-only feedback on cuts, alternatives and risks. Run baselines concurrently. Weigh the full critique before coding.

## 4. Implement

Capture the original UI before visual changes when feasible. For behavior changes and bugs, use `tdd`’s red-green loop. Alignment settles test boundaries. Prove other changes directly.

## 5. Review

Run `rocket-review` with `review_profile.name`, spec and captured evidence. It owns cleanup, rebase, verification, push and independent review. Start the `babysit-pr` wait alongside review where supported.

## 6. Babysit

Run `babysit-pr` with Rocket’s review gate. Keep draft until `lift-off`. Hold merge for blockers or unconfirmed changes to scope or visible behavior.

For tickets run `context-sync`. Report blockers first, PR link, material assumptions, verdict, proof, risks and open status or merge commit.
