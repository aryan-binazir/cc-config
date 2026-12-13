---
name: verify-sandbox
description: "Verify against real services or databases beyond unit tests. Sandbox code, spin up a throwaway stack or database, exercise it and prove cleanup."
disable-model-invocation: false
---

Use `<skill-dir>/scripts/sbx` (`doctor` shows effective config). Explain any need for an isolated alternative. Preserve unrelated workloads and long-lived servers.

1. Assign one ticket/slug key per task. Run `sbx pg <key>` or `sbx redis <key>` as needed. Require `sbx=1` and `sbx.key=<key>` labels even on manually launched containers. Pass printed URLs through environment or flags only.
2. Run real migrations and seed representative synthetic fixtures. Require explicit per-run consent for real data.
3. Always delegate a disposable harness to `implementer` (usually `medium`) in `_scratch/` or session scratch. Personally run it against real behavior, driving UI via browser or PTY. Prove success and at least one failure or edge case per claim. Capture commands and decisive outputs before teardown. Promote lasting coverage gaps to suite tests.
4. Stop temporary services you started. Require `sbx down <key>` clean confirmation or verify alternative cleanup. Use `sbx gc` for stale sandboxes only.

Start with `RESULT: PASS` only for full proof and verified cleanup, otherwise `RESULT: FAIL`. Give each claim, command and output, unanswered questions and cleanup proof. On PRs also comment in collapsed `<details>` with `Sandbox: PASS` or `Sandbox: FAIL` in `<summary>`, each test's method, result, evidence and teardown confirmation.
