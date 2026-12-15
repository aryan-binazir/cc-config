---
name: babysit-pr
description: "Babysit, watch or monitor a PR through CI and review. Fix confirmed failures and findings."
---

Resolve PR URL, head repo and branch. Start clean at the current head. Merge only on explicit authorization or `lift-off`. Handle existing checks and comments first. Only the owning thread watches. Reuse any active watch.

## Wait

Count one configured `bot_window` per green head, including time spent reviewing after green. Skip only the extra delay (`--bot-wait 0`) when repo policy or history confirms no bots or collaborators are expected. When uncertain keep the window.

- T3 Code — use `watch_pull_request` and end the turn. Inspect each wake. Unwatch on handback.
- Elsewhere run `<absolute-skill-dir>/scripts/pr-wait <pr> --until ready` alongside review when possible. Only exit 0 ends waiting. Handle exit 1, then resume. Restart on push.

## Act

- Reproduce current CI failures locally. Fix genuine failures. Rerun infrastructure flakes once and report.
- Verify every unresolved or unanswered comment against source. Read `.macroscope/check-run-agents/*.md` before Macroscope replies. CodeRabbit is advisory. Fix real in-scope bugs minimally, preferring deletion or narrowing. Otherwise reply with reasons, resolve and list follow-ups.
- Verify fixes and commit per repo rules. Rebase if base touched PR files or the branch is BEHIND or DIRTY. Push with `--force-with-lease` after rebasing. Restart checks on each new head.
- GraphQL exhausted — read REST `repos/<owner>/<repo>/pulls/<n>` and `repos/<owner>/<repo>/commits/<sha>/check-runs`.

## Merge gate

For Rocket, route every changed head through `rocket-review` before merge, including CI fixes and rebases. Require every reviewer’s `APPROVE`, passing proof and no open blockers on the exact merge candidate.

Require proof for the entire latest diff, green required checks, elapsed window, all findings fixed or dismissed in writing, required approvals, no changes requested, current base and GitHub mergeability.

For authorized merges ready drafts, fetch, recheck everything and merge through protection using the repo's allowed customary method and `--match-head-commit <verified-sha>`. Follow queues or auto-merge until merged, then watch base merge-commit checks through completion. Hand back if only human approvals remain.

For user-only blockers, closed/obsolete PRs or steps affecting data, production or another branch, use the question tool with PR link, blocker and recommended option first.

Report URL, final head, gate states, fixes, dismissals with reasons and open status or merge commit and base checks.
