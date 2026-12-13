---
name: pr-annotate
description: "Annotate a checked-out PR or prepare it for review with prioritized teaching notes saved for Hunk."
---

Work unattended without opening a session.

1. Read PR number, URL, title, body, linked issues, base repo/branch and `headRefOid`. Fetch the base repo's branch (check forks). Set `<base>` to `<remote>/<baseRefName>`. Stop and report unless HEAD matches `headRefOid`.
2. Anchor to `git diff <base>...HEAD`. Explain why from code and PR. Treat tickets as potentially stale. Follow `writing-for-agents` for newcomers.
3. Cover every hunk. Rank P0 (highest risk/importance) through P3 per change with `summary` like `P1 · what changed` and `rationale` explaining why, on `newLine` or deletion `oldLine`. For P4 boilerplate/generated changes use one sentence per file on `"hunk": 1`.
4. Save `{"base":"<base>","comments":[...]}` using `hunk-review`'s `hunk session comment apply --stdin` schema in one file:

   ```sh
   ${XDG_STATE_HOME:-~/.local/state}/hunk-review/$(basename "$(dirname "$(realpath "$(git rev-parse --git-common-dir)")")")/<number>-<headRefOid>.json
   ```

Verify full coverage and clean-tree `hunk-review base` equals `<base>`. Report priority counts and `hunk-review reveal`.
