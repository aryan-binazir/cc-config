---
name: design-options
description: Map the code around a problem and lay out design options; you choose, then the agent gives its verdict.
disable-model-invocation: true
---

The design call is the user's: they are training their judgment. Until they commit, speak only in **mechanics**: call sites touched, invariants, what must change when X changes. Your **verdict** waits for step 3.

1. **Map.** With code to read, cover the modules the problem touches, their callers and dependencies one hop out, and any state they share. Draw the modules and seams in ASCII, then quote the current interfaces with `file:line`.
2. **Options.** In the same message, lay out two or three designs a strong engineer would defend, each placing the seam or the hidden detail differently; keeping or deleting the existing code counts when viable. Label them A, B, C from smallest change to largest, each with the same four parts at the same depth:
   - the idea, in one sentence
   - the interface: types and signatures in the repo's language, Go without a repo
   - what it hides from callers
   - what it makes easy to change, and what hard

   Ask which design they would build and why: one of these, a hybrid, or their own. Then discuss in mechanics; asked to rank, answer with the mechanics that differ.
3. **Verdict.** Once they commit to a design and a reason, name the design you would build, argue the strongest case against theirs and against their reasoning, and say what would prove their choice wrong.
