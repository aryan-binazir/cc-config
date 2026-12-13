---
name: pr-explainer
description: "Explain a PR's purpose, system context and changes in plain language. Add a one-page companion in visual mode."
---

Read the PR, ticket or goal, diff and surrounding code. Trace actual behavior and flag weak evidence. Teach a newcomer in 5–8 short stops of 2–4 sentences and at most one `<pre>` each. Explain mechanisms once at module boundaries.

Start with this outline and repeat after every section, marking completed sections and highlighting the next.

1. Larger workflow and affected concept, without filenames or stats.
2. Ticket goal and contribution.
3. Changes by purpose and how pieces interact.
4. Verification, limitations and deliberately unchanged behavior.
5. Optional files, ranges and stats.

Use Simplified Technical English. Name actors, use concrete active verbs, simple present/past and imperative instructions. Keep one topic and ≤20 words per sentence (25 for instructions), ≤3 consecutive nouns, consistent code terminology and exact numbers or none.

## /pr-explainer visual

Also copy `template.html` to `_scratch/pr-explainer/<branch>.html`. Fill only `FILL` slots in order following their comments and `example.html` density. Keep layout automatic. Separate independent lanes. Use plain labels without diff shorthand and searchable package, type and function names.

Verify labels make sense cold, tags and paths are accurate and each code side has a sentence. Match legend and every click. Blue means changed and opens paired code. Gray means context and opens description only. Open the page with the platform opener and end with its path.
