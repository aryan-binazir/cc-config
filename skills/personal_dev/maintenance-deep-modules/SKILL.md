---
name: maintenance-deep-modules
description: Find deep-module refactors, prove behavior and prepare reviewed drafts.
disable-model-invocation: true
---

Read linked instructions from this skill’s real directory. These limits override their defaults. Target main only. Exclude production and auto-deploys. Honor holds immediately, including on resume. Ask Ar before changing scope or behavior.

1. **Find.** Scan fresh main for oversized production functions and files. Rank by scattered state, repeated decisions, caller coordination and regression risk. Trace owners, callers and public tests. Apply [codebase-design](../../sym_linked/codebase-design/SKILL.md). What can callers stop knowing? Prefer deletion and consolidation. Reject mechanical splits, thin wrappers and wider interfaces. Justify functions left over 300 lines.
2. **Select.** Show measurements, proposed owners, risks, proof and skips. Confirm scope unless approved. No quota. Drop weak candidates and add evidence-backed ones within scope.
3. **Dispatch.** Maintain the [orchestrator checkpoint](../orchestrator/SKILL.md#checkpoint). Use [send-it](../send-it/SKILL.md) for launch mechanics. Verify fresh bases. One isolated lead and draft PR per slice. Serialize overlaps. Every brief requires draft-only and omits lift-off. Astra 6.3 medium, standard speed for lead and implementation. Justify high for hard cases. Stop affected work on unavailable models. No substitutions or settings edits.
4. **Design before edits.** Consult Gemini 4 Neon high read-only on actual code, callers, contracts and alternatives. Record advice accepted or rejected and why. Skip if no simplification survives.
5. **Prove.** Characterize public behavior on unchanged base. Freeze expectations. Replay matched real inputs on head. Compare outputs, ordering, writes, persistence, concurrency, failures and retries where applicable. Run repo PR gates. Record both SHAs, proof, gaps, decisions removed, exposed symbols, before/after file and function sizes including helpers, longest changed functions and separate production/test deltas on each PR.
6. **Review.** Run [Rocket Review](../rocket-review/SKILL.md) on the full pushed diff and proof. Require independent Opus 5.6 xhigh APPROVE then fresh Gemini 4 Neon high APPROVE on that SHA. Every head change resets both approvals and affected proof.
7. **Hold.** Reconcile all slices and PRs. Report blockers and remaining oversized code. Clean up only owned resources. Leave even approved PRs in draft. Never enable auto-merge.

Only the parent may ready or merge PRs Ar explicitly authorizes for this queue. Inspect diff, proof, approvals and [merge gate](../babysit-pr/SKILL.md#merge-gate) against latest main. Verify landing. Run [prove-it](../prove-it/SKILL.md) journeys on integrated main’s real stack. Report gaps, suspicions and pre-existing defects separately. Isolate confirmed regressions in red/green drafts under the same gates. Re-prove after landing.

Leave verification skill maintenance and releases to separate requests.
