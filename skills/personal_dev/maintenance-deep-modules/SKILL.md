---
name: maintenance-deep-modules
description: Find oversized code, deepen modules and prove behavior survives the refactor.
disable-model-invocation: true
---

Resolve references from this skill’s real directory. Read linked instructions directly. Target main only. Exclude production, including auto-deploys. Honor Ar’s holds immediately. Ask before scope or behavior changes.

## Find

1. Scan fresh main across the requested repos. Rank production functions AND files by size, caller coordination, scattered state, repeated decisions and regression risk. Trace callers, existing owners and public tests.
2. Apply [deep modules](../../sym_linked/codebase-design/SKILL.md). What can callers stop knowing? Delete redundancy and consolidate existing owners first. Hide substantial behavior behind small interfaces. Prefer small functions. Justify any remaining over 300 lines. Reject mechanical splits, thin wrappers, wider public APIs and cosmetic churn.
3. Show ranked candidates with measurements, proposed ownership, risks, proof and justified skips. Batch disjoint slices and serialize overlaps. Stop for approval unless already authorized.

## Execute

Use [orchestrator’s checkpoint](../orchestrator/SKILL.md#checkpoint) and [send-it’s launch mechanics](../send-it/SKILL.md) with these overrides throughout. Every worker is draft-only. Omit lift-off from all briefs.

- One isolated lead and one draft PR per approved slice. Verify fresh base and checkout. Leads and implementers use Astra 6.3 medium, standard speed. Justify high for hard cases. Stop affected work on unavailable models. No substitutions or settings edits.
- Before edits, consult Gemini 4 Neon High read-only on the actual code, callers, contracts and alternatives. Record which advice you adopted or rejected and why. Skip with evidence if no worthwhile simplification survives.
- Treat public tests as contracts. Characterize gaps on unchanged base first. Keep expectations fixed. Compare matched real inputs on base and head for output, ordering, writes, persisted state, concurrency, failures and retries as applicable. Run repo gates.
- In each PR report base/head SHAs, before/after function and file sizes across all touched code including helpers, longest changed functions, separate production and test deltas, exposed symbols, decisions removed from callers, behavior, proof and gaps.
- Run [Rocket Review](../rocket-review/SKILL.md) on the full pushed diff and proof. Require independent Opus 5.6 xhigh APPROVE, then a fresh Gemini 4 Neon high reviewer’s APPROVE on that same SHA. Every fix or rebase resets both reviews and affected proof.

## Integrate

Only the parent may ready or merge, only with Ar’s explicit authorization for this queue. Default to drafts. Inspect each diff, proof and current head against latest main. Require both approvals and the [merge gate](../babysit-pr/SKILL.md#merge-gate). Verify landed changes.

After landing, apply [prove-it](../prove-it/SKILL.md)’s journey and evidence protocol to integrated main using the project’s real stack. Preserve these permission limits. Separate regressions from pre-existing defects and suspicions. Isolate confirmed regressions in red/green fix PRs under the same gates. Re-prove after landing.

Reconcile every slice and PR. Report outcomes, remaining oversized code, unverified behavior and cleanup. Remove only owned temporary resources. Leave verification-skill maintenance and releases to separate requests.
