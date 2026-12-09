---
name: pr-annotate
description: Annotate the checked-out PR's diff in Hunk with prioritized teaching notes.
disable-model-invocation: true
---

Teach the user the checked-out PR through notes in their live Hunk session, driving Hunk as the `hunk-review` skill describes.

1. **PR.** `gh pr view --json number,baseRefName,headRefOid,title,body,closingIssuesReferences,isCrossRepository,url`. Fetch `baseRefName` from the remote of the PR's base repo (on a fork, often other than `origin`); `<base>` is `<remote>/<baseRefName>`. Proceed once `git rev-parse HEAD` equals `headRefOid`; on a mismatch, report it and stop.
2. **Session.** `hunk session list`. Reuse this repo's session and say so. With none, open `hunk diff <base>...HEAD` in a new pane through the `herdr` skill when `HERDR_ENV=1`; elsewhere the user runs it. Then `hunk session reload --repo . -- diff <base>...HEAD` and `hunk session comment clear --repo . --yes`, so one session shows the PR's diff, free of notes from an earlier run.
3. **Read** `hunk session review --repo . --include-patch --json`: note anchors come from the diff Hunk shows. The why comes from the code and the PR description; a linked ticket is background that may be stale.
4. **Notes.** Rank each change **P0** (the most important or dangerous part of this PR) down to **P4** (who cares: generated, protobuf, boilerplate).
   - P0–P3: one note per change. `summary` is `P1 · what changed`; `rationale` is the why.
   - P4: one note per file, one sentence, on its first hunk.

   Each note teaches a reader new to this system, as briefly as it can; write it by the `writing-for-agents` skill.
5. **Apply** the notes as one `hunk session comment apply --repo . --stdin --focus` batch. Done when `hunk session review --repo . --include-notes --json` shows every hunk either carrying a P0–P3 note or sitting in a file with a P4 note.
