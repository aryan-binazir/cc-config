---
name: prune-tests
description: Cut low-signal unit tests and measure time saved.
disable-model-invocation: true
---

1. Run the suite. Rank files by cost and coverage overlap.
2. Which regression would escape? Compare assertions across layers. Cut tautologies, duplicates and tests that only verify their mocks. Keep the clearest check per distinct failure. Unsure? Reproduce the bug in a scratch copy and see what fails.
3. Delete unused fixtures. Inspect coverage losses, restore unique checks and run the project gate.
4. Time three uninstrumented runs per revision. Alternate order. Match runtime, dependencies, workers and caches. Report tests and files cut, median wall times, percent saved, failures and coverage gaps.
