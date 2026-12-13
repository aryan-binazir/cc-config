---
name: code-review-ar
description: "Review a branch, diff committed changes against main or judge merge readiness. Run parallel reviewers unless explicitly asked for code-review-ar single."
---

```bash
BASE=$(git merge-base origin/main HEAD || git merge-base origin/master HEAD)
git diff "$BASE"..HEAD
git log --oneline --no-merges "$BASE"..HEAD
git diff --stat "$BASE"..HEAD
```

Review only intentional branch changes. Exclude pre-existing issues, upstream changes and rebase noise. Give three independent parallel subagents the same diff, repo rules, surrounding conventions and supplied contract/scope. Assign one pair each and integrate findings. Explicit `single` from user or calling skill means one pass over all six.

1. Correctness and regressions, including contracts and integrations.
2. Security (injection, auth, secrets, exposure) and performance (N+1, leaks, avoidable work).
3. Maintainability (including error handling and test gaps) and edge cases (including races).

Report only actionable issues under `## Critical` (must fix), `## High` (should fix), `## Low` (consider) and doubts under `## Uncertain`. Use `- [file:line] - defect and impact`, explaining uncertainty. State when clear.

End `## Verdict` with one summary sentence then exactly one standalone token. `APPROVE` means merge as-is, `APPROVE WITH FIXES` after specified fixes, `NEEDS FIXES` requires further work.

Also save `_scratch/_reviews/<branch>-review.md` (current branch, `/` → `-`):

```md
## Verdict
<token>
## Blocking
BLOCKING | NON-BLOCKING - <one sentence>
## Findings
- [severity] [file:line] - defect and impact
```

Clean review uses `APPROVE`, `NON-BLOCKING - No findings worth blocking over.` and `- None.`
