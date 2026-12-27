---
name: maintenance
description: On explicit $maintenance requests, find refactors and merge worthwhile ones to main.
disable-model-invocation: true
---

Resolve links from this skill’s real directory. Target `main` only. Exclude production, including auto-deploys. Ask Ar before scope or behavior changes and irreversible decisions.

1. **Scan.** Refresh `main`. Follow [$mattpocock-skills:improve-codebase-architecture](../../sym_linked/improve-codebase-architecture/SKILL.md) through its report. Triage every candidate.
2. **Delegate.** Record each branch before dispatch. One subagent per candidate. Serialize overlaps. Each follows [$ask-adversary-in-block](../ask-adversary-in-block/SKILL.md) with evidence, questions and “Is this worthwhile?” Return a justified skip or implement in an isolated worktree.
3. **Verify.** Workers prove behavior on real inputs, then run $rocket-review. Return draft PRs with verdicts and evidence by SHA.
4. **Resolve.** Only you, the orchestrator, merge or close. Inspect each diff and proof against latest `main`. Return stale or fixable work for recheck. Merge worthwhile, approved, green heads to `main`. Close the rest with reasons. Reconcile every worker branch on the forge, including interrupted runs. Report each outcome and link. Done only when every PR from this pass is confirmed merged to `main` or closed.
