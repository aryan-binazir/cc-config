---
name: design-options
description: "Map design options. Give your verdict only after the user chooses and explains why."
disable-model-invocation: true
---

Until step 4 discuss only mechanics (call sites, invariants, what changes when X changes), even if asked to rank.

1. With code available, map affected modules, callers and dependencies one hop out, shared state and seams in ASCII. Quote interfaces with `file:line`.
2. In the same message present 2–3 defensible designs with different seams, including retention or deletion when viable. Label A–C by increasing change size. Give equal depth to each idea (one sentence), typed interface (repo language, otherwise Go), hidden details and easy vs hard changes.
3. Ask what they'd build and why, welcoming hybrids or alternatives.
4. Once they commit with reasons, give your pick, the strongest case against their choice and reasoning, and what would prove them wrong.
