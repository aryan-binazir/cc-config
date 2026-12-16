---
name: verify-sandbox
description: Verify behavior against disposable services or databases and prove cleanup.
---

Use `<skill-dir>/scripts/sbx` with a unique task key (`pg`, `redis`, `run`). Label manual containers `sbx=1` and `sbx.key=<key>`. Pass URLs via environment or flags only. Explain any isolated alternative.

Run real migrations. Seed synthetic data unless Ar explicitly approves real data for this run. Confirm the intended build and isolated dependencies are ready.

Prefer repo tooling. Exercise only affected flows through the real user-facing interface. Prove success and a failure or edge case per claim. Check observable results and relevant side effects. Save commands, results and evidence where they survive cleanup.

Stop only what you started. Verify `sbx down <key>` reports clean or prove equivalent cleanup.

Lead with `RESULT: PASS` only with full evidence and cleanup, otherwise `RESULT: FAIL`. Include proof and gaps. On PRs post the evidence in `<details>` with `Sandbox: PASS` or `Sandbox: FAIL` in `<summary>`.
