---
name: code-review-ar
description: Review committed branch changes for merge readiness.
---

Review the supplied commit range or changes since the merge base with `origin/main` (fallback `origin/master`). Leave source and Git untouched.

Run independent parallel reviewers with the same diff, repo rules and supplied scope. With `single`, review alone.

Consolidate actionable findings under `## Critical` (must fix), `## High` (should fix), `## Low` (consider) or `## Uncertain` (explain doubt). Cite file:line, defect and impact. Say when clear.

End `## Verdict` with one sentence then one standalone line of `APPROVE` (as-is), `APPROVE WITH FIXES` (after listed fixes) or `NEEDS FIXES` (another round).
