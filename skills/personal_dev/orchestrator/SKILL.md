---
name: orchestrator
description: "Work through a queue of tickets until each is ready for review or merged."
disable-model-invocation: true
---

`$orchestrator [lift-off] <parent issue | ticket list | local plan>` runs one queue. Keep advancing every independent ticket while others await decisions, checks or merges.

## Scope and permission

Read the spec, acceptance criteria and dependencies. For a parent, enumerate every page of children recursively. Account for every child, including completed work. Use grouping issues and Wayfinder decisions as context. If the plan lacks implementation tickets, propose shippable slices for confirmation.

Keep drafts open by default. Only the user's explicit instruction authorizes merging. `lift-off` at launch or later covers the agreed queue, including tickets still blocked. A narrower request covers only named tickets or revisions. Respect later holds, limits and withdrawals immediately. Hold new tickets and scope changes for confirmation.

Handle follow-ups conversationally. Answer progress questions without changing state. A requested correction blocks that ticket until implemented and verified. Keep other tickets moving.

## Checkpoint

Give each run a unique slug. Save its checkpoint at `$(git rev-parse --path-format=absolute --git-common-dir)/orchestrator/<slug>.md` in the starting repo. Record source, scope, target branches, user instructions and each ticket's dependencies, state, worker, checkout, branch, PR, base and head SHAs, evidence and next action. Update on every transition.

For `$orchestrator resume <slug>` or follow-ups, use the named or current queue. If neither is clear, select the only active queue or ask. Before dispatch, reconcile with the tracker, live workers, Git and PRs. Reuse existing work. Verify merge authority against the user's actual instructions.

## Run

Before dispatch, resolve [Rocket](../rocket/SKILL.md) from this skill's real directory. Run its `scripts/resolve_config.py` for the selected profile. Require `ok: true`. Use `plan_profile.config.checkout` to set concurrency. In branch mode, allow one worker at a time per repo. Parallel workers require separate worktrees.

Resolve `defaults.babysit` on every revision, resume and `lift-off`. Both modes require [Rocket's merge gate](../babysit-pr/SKILL.md#merge-gate), including any applicable bot window.

- `true` — You alone monitor via [babysit-pr](../babysit-pr/SKILL.md).
- `false` — After review, check once. Skip PR monitoring, watches and polling. Report pending work (including merge queues and post-merge checks) with `$orchestrator resume <slug>` and keep independent tickets moving.

Start now. Repeat on worker results, PR events and user decisions.

1. Refresh children and dependencies. Require the prerequisite change on the target branch. Surface cycles, missing children and external blockers. Revisit parked tickets when their blocker changes.
2. Claim each pending, unblocked ticket in the checkpoint before dispatch. Fill free slots immediately. Serialize conflicting edits and per-repo checkout setup. Track active workers to avoid duplicate dispatch.
3. Validate results as they arrive. Delegate all edits, fixes and rebases to the owning worker. Park a ticket if a retry makes no progress. Record what would unblock it.
4. Show each verified draft as soon as Rocket approves the current head, required checks pass, any applicable bot window closes and findings are resolved. Include the ID, PR, head, behavior, evidence links and what needs judgment. Merge authorized tickets as soon as the [merge requirements](#merge-and-finish) pass. Refill free slots.
5. Pause only when no work can advance. Show outstanding tickets, blockers and next actions. Give the exact resume command if the host can't wake you. For tracked tickets handle [context-sync](../context-sync/SKILL.md) once at landing or handoff, within posting permissions.

## Worker dispatch

- In T3 Code, use delegated tasks and completion events. Request worktree isolation in worktree mode and a shared checkout in branch mode.
- Inside Herdr (`HERDR_ENV=1`), when authorized, follow the `herdr` skill. Use Rocket's checkout step first, then start a named agent per ticket in a pane at that path.
- Elsewhere, use native subagents or a supported CLI runner.

Run Rocket's checkout step once per new ticket unless the host supplied a worktree. In that case verify the repo, base, branch and clean path, then reuse it. Pause on mismatch. Record the host and worker identifiers (task ID or pane ID and agent name) in the checkpoint. Reconnect to live workers on resume. Treat completion events as a signal to verify the PR and evidence.

## Worker brief

Pass Rocket's absolute path, ticket, spec, repo, target base, profile and evidence requirements. Apply these overrides to Rocket.

- One draft PR per ticket. Use the requested or default branch for `--base-branch`, review and PR base. Assign stable local IDs. For T1 use `<slug>-t1` as Rocket's unticketed task slug.
- Follow Rocket through `rocket-review`. The orchestrator owns PR monitoring, merging and `context-sync`. Return the checkout, branch, PR, full head SHA, evidence and blockers.
- Before any retry, confirm the previous worker stopped. In branch mode with a clean checkout, use Rocket's `scripts/ensure_branch.py --checkout-mode branch` with the recorded ticket, branch and base to switch back. Require `ok: true` and verify the checkout and active branch before edits or rebases.
- In a dirty checkout, resume in place without checkout setup only if the branch and pending edits belong to that ticket. Otherwise preserve the edits and pause that checkout.
- For corrections and confirmed failures, record the blocker and resume at implementation in the same checkout, even for an existing PR. Apply the fix before rerunning review on that PR.

## Evidence

Reuse proof only for identical scope, current target tip and PR head. Explain inapplicable checks. Missing or failed required proof blocks readiness. Run missing checks read-only or in disposable checkouts. Workers own all tracked changes and submit them for review.

- Follow [Rocket Review](../rocket-review/SKILL.md) for live and formal verification. Before risky changes, check applicable models and proofs unless global `AGENTS.md` → Local verification defers them. Use `statechart` for TLA+ and Lean 4 results. Check assumptions against real code and report bounds and gaps. Replay and resolve counterexamples before proceeding. Never weaken a rule to pass.
- For performance-sensitive changes, repeat the same isolated workload on base and head. Check equivalent results and compare against the target.

## Merge and finish

Test interacting changes together before merge in a disposable checkout. Record the tested SHAs and clean up. Merge one PR at a time per base. Recheck scope, permission, current base, head and Rocket's PR gate immediately before merging. If merging deploys to production, require the release gate first. Require `--match-head-commit <verified-sha>` or an equivalent atomic head check. Otherwise pause that ticket.

A changed target tip, head or scope invalidates readiness and requires fresh verification and independent review. Flag stale bases immediately and have the worker rebase onto the current tip before those checks. When merging a batch into one base, refresh only the next candidate at a time.

In-scope fixes and rebases retain ticket or queue permission. Revision-specific permission expires on a head change. Confirm each merge before releasing dependents.

After all tickets land, verify the original goal on the final base. If it fails, report the failing steps and landed SHAs. Ask how to proceed before adding work or reverting. Only report completion on success.
