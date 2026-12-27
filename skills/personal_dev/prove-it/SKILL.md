---
name: prove-it
description: "Test shipped behavior on a throwaway full stack. Fix and merge confirmed defects through reviewed PRs."
disable-model-invocation: true
---

Workers own setup, testing and fixes. Coordinate, adjudicate disputes and review diffs.

1. Pull and build latest `main` across scope. Share one `verify-sandbox` environment with `sbx` Postgres/Redis, real host services, stand-in auth for unlimited synthetic users and proxied frontend dev server.
2. Parallelize by complete journey on the requested model/effort. Share the brief below, reuse evidence and let workers own fixtures. Drive the real SPA with Playwright using the in-page auth SDK stub and stand-in tokens for synthetic users. Add adversarial verification for money, scores or irreversible state. Monitor ERROR/panic/5xx throughout.
3. Report suspected defects, cosmetic issues and intended behavior separately. Optionally check plans against specs via `call-codex`.
4. For each confirmed defect, give a native worker the repro, an isolated worktree and [Rocket](../rocket/SKILL.md)’s absolute path. Have it read that file and run `$rocket lift-off`, verifying and reusing its checkout. Require `tdd`, project checks and a passing replay on the fixed build. Include `verify-sandbox` evidence and “What users will see” bullets in the PR before review.
5. Resume interrupted workers with their checkout and evidence. Take over pending PRs under Rocket’s review, readiness and merge gate. Respect its babysit setting. Follow global `AGENTS.md` → Local verification for PR checks and the gate on the release revision. Clean up owned resources and consolidate results.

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
