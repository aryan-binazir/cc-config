---
name: orchestrator
description: "Run Rocket tickets in parallel and present verified drafts for review."
disable-model-invocation: true
---

`$orchestrator <parent issue | ticket list | local plan>` runs continuously within that scope. `resume` continues it. `status` and `show T2` only inspect progress.

## Queue

Read the spec, implementation tickets, acceptance criteria and blocking links. Preserve ticket IDs or assign stable T1, T2, … for local work. Keep decisions from Wayfinder as context. If the plan lacks tickets, propose independently shippable slices for the user to confirm.

Keep an untracked checkpoint at `_scratch/orchestrator/<slug>.md` in the starting checkout. Record scope, dependencies and each ticket's state, worker, checkout, PR, base and head SHAs, evidence, review decisions and next action. Update it on each transition. On start or resume reconcile with live workers, Git, PRs and the tracker before dispatch. Recover work in place. Only the user can authorize a merge.

Identify promises shared across tickets. For risky new protocols, model competing actions with TLA+ before implementation. For a rule that must hold at every size, use a Lean 4 proof where warranted. Read the installed `statechart` instructions to check and explain either. Feed counterexamples back into the design. Hold only affected work for unresolved decisions.

## Worker brief

Resolve [Rocket](../rocket/SKILL.md) from this skill's real directory. Give each worker its absolute path, one ticket, repo, spec, verification requirements and requested Rocket profile. Follow Rocket through independent review only. Rocket owns checkout. Parallel tickets need separate worktrees. Workers return the draft PR, full head SHA, evidence and blockers. Only the orchestrator watches and merges.

## Run until settled

Run immediately and on each worker result, PR event or user reply.

1. Refresh the queue. A dependency clears when its change is present in the target base. Trace cycles, missing dependencies and failed prerequisites to the ticket that needs action.
2. Dispatch pending, unblocked tickets up to capacity. Serialize conflicting edits. Claim each ticket in the checkpoint before launch. Reuse its worker, checkout and draft PR on retries.
3. Validate each result as it arrives. Return failures, conflicts and user corrections to the worker. Recover interrupted workers after confirming they stopped. Park a ticket after a retry makes no progress. Record the specific event that would unblock it. Ask the user only for decisions you can't resolve. Keep unrelated work moving.
4. Present newly ready drafts immediately. Refill free slots without waiting for the batch or human review. Use [babysit-pr](../babysit-pr/SKILL.md) for PR events and Rocket's gate. Reconsider parked tickets when their blocker changes. Wait on host notifications only when nothing can advance.
5. When only human or external blockers remain, show the inbox and the next unblock action for each. Provide the exact resume command if the host can't wake you. Finish only when every in-scope change has landed and the combined behavior passes, or the user stops the run.

## Evidence

Reuse proof for the same scope, base and head. Run missing checks yourself. Mark inapplicable checks with a reason. Missing or failed required proof blocks readiness.

- Exercise each changed behavior live through its public interface. Use [verify-sandbox](../verify-sandbox/SKILL.md) for real services, including failure cases and cleanup.
- Run affected project verification skills. For uncovered high-risk properties follow `create-formal-verification-skill`. For drift follow `maintain-formal-verification-skill`. Check model steps against the implementation, state bounds and proof gaps, and replay counterexamples against real code. Never weaken a property to pass.
- For performance claims or sensitive paths, compare base and head under the same isolated workload. Check equivalent results and report repeated measurements against the agreed target.
- Before merging interacting changes, exercise their shared journey and invariants together in a disposable checkout. Record the tested SHAs and clean up. Rerun affected checks when inputs change. Verify the original objective on the final base.

## Review inbox

**Ready for human review** requires Rocket approval, passing required checks and evidence on the current revision, and no open blocker. Keep the PR draft. Show ID, linked PR, head, behavior, evidence links and what to inspect. Group the rest by queued, running, blocked, accepted and landed.

- `accept T1 T3` records the user's acceptance of those ready revisions and leaves drafts open.
- `reject T2 <reason>` withdraws acceptance and merge permission and returns T2 for revision.
- `lift-off T1` or `lift-off all accepted` authorizes only the selected accepted revisions. Recheck each through Rocket's merge gate. Confirm the merge before releasing dependents.

A changed head or scope revokes readiness, acceptance and merge permission. Recheck the affected evidence and return the new revision for review.
