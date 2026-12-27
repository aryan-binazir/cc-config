---
name: prove-it
description: "Prove shipped behavior works for real with a pre-launch shakedown on a throwaway full stack and fix confirmed defects through reviewed PRs."
---

Workers own setup, testing and fixes. Coordinate, adjudicate disputes and review diffs.

1. Pull and build latest `main` across scope. Share one `verify-sandbox` environment with `sbx` Postgres/Redis, real host services, stand-in auth for unlimited synthetic users and proxied frontend dev server.
2. Parallelize by complete journey on the requested model/effort. Share the brief below, reuse evidence and let workers own fixtures. Drive the real SPA with Playwright using the in-page auth SDK stub and stand-in tokens for synthetic users. Add adversarial verification for money, scores or irreversible state. Monitor ERROR/panic/5xx throughout.
3. Report suspected defects, cosmetic issues and intended behavior separately. For each confirmed defect, give a native worker the repro and its own isolated worktree. Optionally check plans against specs via `call-codex`. Have each worker run `$rocket lift-off` with `tdd` and project checks. Before review, replay the repro on the fixed build and include `verify-sandbox` evidence and “What users will see” bullets in the PR. Resume interrupted workers with their checkout and evidence.
4. Let Rocket handle review, readiness and merge under its gate and babysit setting. For production, require the final revision to pass `make check-release` where available. Clean up owned resources and consolidate results.

## Include verbatim in tester briefs

- Own users, own tenants, own data: create yours, touch only yours.
- The checkout is read-only; harness code lives in `_scratch/`.
- Shared services keep running; stop only what you started.
- SQL reads state or moves a time gate that has no product path; everything else goes through real HTTP or the UI first.
- Every finding carries severity P0-P3, CONFIRMED or SUSPECTED, and file:line.

## Report

```
CLAIM <name>: VERIFIED | FAILED | NOT VERIFIED — evidence
PR #n: what users will see · merge status, pending checks and blockers
OPEN: P<n> CONFIRMED|SUSPECTED file:line — one line each
OWNED RESOURCES: cleaned up · UNRELATED WORK: preserved
```
