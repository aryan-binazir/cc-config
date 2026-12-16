# From idea to merge

For one defined change, run [`$rocket <ticket>`](skills/personal_dev/rocket/SKILL.md).
For several tickets, start at the first step you need.

## Plan

1. Resolve questions with `$grill-with-docs`. Use `$wayfinder` when decisions span sessions.
2. Use `$to-spec` to consolidate scattered decisions. Skip it if the conversation or parent issue already explains the feature.
3. Use `$to-tickets` to split the plan into testable changes. Review what each delivers and what blocks it.

## Run the queue

Give [`$orchestrator`](skills/personal_dev/orchestrator/SKILL.md) a parent issue, ticket list or local plan. It checks risky designs before coding and runs Rocket workers in parallel, one draft PR per ticket. If T2 needs T1, T2 waits until T1 lands. T3 can proceed while you review T1.

Worker results, PR events and your replies keep the queue moving. If the host can't wake it, run `$orchestrator resume` in the starting checkout.

## What the verification skills do

Imagine two printers fetching the same print job. If both see it as available before either claims it, the document prints twice.

| Question | Tool |
| --- | --- |
| Can timing break the rule? | `$statechart` writes a TLA+ model. TLC explores the possible orderings within its limits. The chart shows the shortest path to a violation. |
| Does taking the first job preserve the order of the rest, for any queue length? | Lean 4 proves a precise rule under stated assumptions. `$statechart` checks and explains the proof and flags gaps. |
| Can this happen in the app? | [`$verify-sandbox`](skills/personal_dev/verify-sandbox/SKILL.md) runs two workers against a disposable queue. Check that exactly one claims the job. Confirm cleanup. |
| How do we keep checking? | `$create-formal-verification-skill` builds a project check and demonstrates it catches a deliberate break. Run the generated skill on future changes. |
| Did the model fall behind? | `$maintain-formal-verification-skill` compares it with current code and distinguishes stale assumptions from product bugs. |

A proof about queue order says nothing about two printers claiming the same job. Check that the model matches the code and replay failures in the app.

## Review and merge

- `status` lists the queue. `show T1` shows the draft, independent review and evidence. For performance claims, look for repeated comparisons on the same workload.
- `reject T1 <reason>` sends it back. `accept T1` approves that revision. A changed head or scope needs fresh acceptance.
- `lift-off T1` or `lift-off all accepted` authorizes merging through Rocket's checks. The orchestrator tests interacting changes together before merge and verifies the original goal after everything lands.

## When a mistake repeats

Start with the API. Let a printer claim the next job in one atomic operation. Catch regressions with types, lint rules, tests and CI. Verify remaining risks with models and live runs. Reserve instructions and human review for decisions that need judgment.
