---
name: eng-ticket
description: "Scope or draft engineering tickets, or review and tighten existing tickets for autonomous $rocket implementation."
---

Deliver ticket text only. Ground it in repo rules, real components, patterns and checks. Outside a repo state assumptions. Default to implementation. Use Spike / ADR for research or decisions outside `$rocket`.

## Generate

Ask one consolidated round at most. Resolve scope, architecture, integration, rollout/migration, validation and risky assumptions. Treat doubtful decisions as structural. Reserve `[DECIDE: ...]` for cosmetics.

Return concise Markdown directly unless analysis was requested first. Keep these exact headings for `rocket-review`. Only Notes is optional.

```md
# <imperative title naming the surface>
## Goal
<why now, what it unlocks, observable completion>
## Accepted scope
<named components and purposes, behavior, decisions, ownership and integration boundaries>
## Assumptions
<defaults, error handling, operational expectations and limits>
## Out of scope
<explicit exclusions>
## Validation approach
<runnable checks, exact known commands and manual proof of scope>
## Notes
<brief hints or follow-ons>
```

For Spike / ADR use instead:

```md
# <title>
## Goal
<decision or uncertainty>
## Context
<why now>
## Questions to answer
<bounded questions>
## Deliverable
<artifact>
## Out of scope
<exclude implementation>
```

## Review

Check type and every required section. Challenge missing rationale, unnamed defaults, purposeless file lists, hidden assumptions, integration gaps, weak exclusions and unverifiable claims. Propose splits for oversized tickets. Tighten until independent implementers would converge.

```md
## Verdict
Ready for rocket | Needs work
## Findings
- [section] - <gap and remedy>
## Suggested fixes
- <concrete rewrite per gap>
```

Append the rewritten ticket only on request.
