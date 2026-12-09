---
name: pr-annotate
description: Save prioritized teaching notes on the checked-out PR's diff for Hunk to reveal at review time. Use when asked to annotate a PR or to ready one for the user's review.
---

Teach the user the checked-out PR through notes saved for Hunk, unattended: no live session, no questions.

1. **PR.** `gh pr view --json number,baseRefName,headRefOid,title,body,closingIssuesReferences,isCrossRepository,url`. Fetch `baseRefName` from the remote of the PR's base repo (on a fork, often other than `origin`); `<base>` is `<remote>/<baseRefName>`. Proceed once `git rev-parse HEAD` equals `headRefOid`; on a mismatch, report it and stop.
2. **Read** `git diff <base>...HEAD`: note anchors come from this diff. The why comes from the code and the PR description; a linked ticket is background that may be stale.
3. **Notes.** Rank each change **P0** (the most important or dangerous part of this PR) down to **P4** (who cares: generated, protobuf, boilerplate).
   - P0–P3: one note per change, on its `newLine` (`oldLine` for a deletion). `summary` is `P1 · what changed`; `rationale` is the why.
   - P4: one note per file, one sentence, on `"hunk": 1`.

   Each note teaches a reader new to this system, as briefly as it can; write it by the `writing-for-agents` skill.
4. **Save** `{"base": "<base>", "comments": [...]}`, `comments` being `hunk session comment apply --stdin`'s (the `hunk-review` skill), as the one file for this sha:

   ```sh
   ${XDG_STATE_HOME:-~/.local/state}/hunk-review/$(basename "$(dirname "$(realpath "$(git rev-parse --git-common-dir)")")")/<number>-<headRefOid>.json
   ```

   Done when every hunk of the diff either carries a P0–P3 note or sits in a file with a P4 note, and `hunk-review base` on the clean tree prints `<base>`. Tell the user the count by priority; `hunk-review reveal` shows the notes in their Hunk session.
