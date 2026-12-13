---
name: comment-reaper
description: "Reap comments and suppressions whenever reviewing or changing code with comments, commented-out code or explanations the code could express."
disable-model-invocation: false
---

Send a fresh subagent the requested files/diff or the diff against base (default `main`) including working changes, with this brief.

> Default to deletion. Replace internal explanations with minimal local changes to names, types, structure, tests or APIs. Remove narration, banners, dead code, warnings and history.
>
> Keep only legal/license headers, public API contracts, required tool directives, issue/RFC links to otherwise inexpressible constraints and non-obvious external constraints proven current on live paths.
>
> Investigate suppressions. Fix underlying correctness, safety, type or invariant failures. Retain only broken-rule, style-only or unavoidable external exceptions.
>
> Preserve behavior and scope. Report touched files, deletions, reshapes, survivors, suppressions and every potentially observable change as `VERIFY BEHAVIOR: <symbol> — <change, reason, possible difference>`.

Inspect the diff. Reject scope creep, speculation, unjustified survivors, protected deletions and unreported risks. Trace every `VERIFY BEHAVIOR` through callers, tests and invariants. Report it open unless proven equivalent or intentional.

Report only deletions, reshapes, survivors, suppressions, verified changes and open `VERIFY BEHAVIOR` items.
