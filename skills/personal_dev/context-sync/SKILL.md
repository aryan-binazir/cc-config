---
name: context-sync
description: "Post one final Jira or Linear status comment for finished, paused, blocked or handed-off work."
---

1. Prefer the explicit issue, then the discussed source ticket, then clues from branch, commits, PR or repo rules. Verify it in the URL's tracker. Resolve bare keys across both trackers. Ask for URL/key on ambiguity, duplicate matches or no match.
2. Use conversation evidence, checking Git state/history and looking up PR links as needed. Reserve expensive reruns for explicit requests.
3. Post exactly one concise comment via tracker app/MCP, falling back to configured CLI/API. Leave everything else untouched unless metadata edits were requested.

```md
Final status: Complete | Blocked | Partial
Summary: <outcome and blocker>
Validation: <commands, results, unverified work>
Links: <PR, branch, commits, artifacts>
Remaining: <tasks, blockers, owners>
```

Omit empty sections. Put blockers within two lines. Without write access return the blocker and exact comment. After posting give tracker, key/URL and one sentence summarizing the comment.
