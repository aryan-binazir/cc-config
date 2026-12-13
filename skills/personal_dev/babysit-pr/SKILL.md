---
name: babysit-pr
description: "Babysit, watch or monitor a PR through CI and review. Fix confirmed failures and findings."
---

Resolve PR URL, head repo and branch. Start clean at the current head. Merge only on explicit authorization or `lift-off`. Handle existing checks and comments before watching for new events. Only the owning thread watches, once per PR.

## Wait

Each green head (including no CI) gets one configured `bot_window`.

- T3 Code — `watch_pull_request` and end the turn. Inspect each wake. At green, `unwatch_pull_request` and finish the window with `pr-wait`. Skip straight there without CI.
- Elsewhere or during that window, run `<absolute-skill-dir>/scripts/pr-wait <pr> --until ready` as one long command or Claude Monitor (`timeout_ms: 1800000`, rearm on expiry). Exit 1 needs attention, including new comments. Restart after handling, pushing or resuming. Only exit 0 ends waiting (green, window elapsed and no unresolved threads, or merged). End uneventful turns silently.

## Act

- Reproduce current CI failures locally. Fix genuine failures. Rerun infrastructure flakes once and report.
- Verify every unresolved or unanswered comment against source. Read `.macroscope/check-run-agents/*.md` before Macroscope replies. CodeRabbit is advisory. Fix real in-scope bugs minimally, preferring deletion or narrowing. Otherwise reply with reasons, resolve and list follow-ups.
- Verify each fix, commit per repo rules, push and restart watching.
- Base touched PR files, BEHIND or DIRTY — rebase, push this branch with `--force-with-lease` and await green again.
- GraphQL exhausted — read REST `repos/<owner>/<repo>/pulls/<n>` and `repos/<owner>/<repo>/commits/<sha>/check-runs`.

## Merge gate

Require proof for the entire latest diff, green required checks, elapsed window, all findings fixed or dismissed in writing, required approvals, no changes requested, current base and GitHub mergeability.

For authorized merges ready drafts, fetch, recheck everything and merge through protection using the repo's allowed customary method and `--match-head-commit <verified-sha>`. Follow queues or auto-merge until merged, then watch base merge-commit checks through completion. Hand back if only human approvals remain.

For user-only blockers, closed/obsolete PRs or steps affecting data, production or another branch, use the question tool with PR link, blocker and recommended option first.

Report URL, final head, gate states, fixes, dismissals with reasons and open status or merge commit and base checks.
