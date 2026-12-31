---
name: send-it
description: Launch approved work in T3 or Herdr when Ar says “send it”, “kick it off” or “same flow” during planning.
---

One implementer per approved feature in the planning host (Herdr when `HERDR_ENV=1`, otherwise T3 on Beelink). Keep decisions here.

1. Resolve projects. Reuse matching launches.
2. Check the host's capabilities. Default implementer to Codex `gpt-6.3-astra` (medium, standard speed, `serviceTier: "default"`), independent reviewer to `claudeAgent` `claude-opus-5-6` (xhigh). An unqualified model applies to the implementer. Honor role-specific overrides. Stop and report unavailable selections.
3. Resolve the installed Rocket `SKILL.md` on the implementer host through symlinks. Stop unless readable. Start the brief with `/rocket gpt lift-off` (Codex CLI: `$rocket gpt lift-off`), then “Read and follow <resolved absolute path>”. Include scope, example, exclusions, code pointers, acceptance scenarios, resolved roles and the contract below.
4. Launch the selected implementer with isolated `amb/<slug>` worktrees from `origin/main` for all affected repos. Tell Rocket to verify and reuse them.
   - T3: Call `t3_thread_launch` with a stable request ID per feature and `startFromOrigin: true`.
   - Herdr: Follow the `herdr` skill. Fetch each base and run `herdr worktree create --cwd <repo> --branch amb/<slug> --base origin/main --no-focus`. Use `herdr agent start` in the primary worktree's root pane, then `herdr agent prompt` with the brief and all checkout paths.
5. Verify the implementer started work, return the exact T3 link or Herdr workspace, pane ID and agent name, then continue planning immediately.

## Thread contract

- Override Rocket defaults for this run only. Implement in this thread. Use a T3 delegate or named Herdr agent only for independent review. No substitutions or settings edits.
- Follow repo gates and TDD. For UI changes capture real before/after screenshots and short recordings on phone and desktop. Verify playback and link sanitized evidence in PRs and handback.
- Review pushed heads against the brief, full diff and evidence. Fix and recheck. Report PRs, SHAs, checks, verdict and blockers.
- Open draft PRs against main assigned to Aryan Binazir. Honor Ar’s holds. Ready and merge only through Rocket’s merge gate. Ask Ar before changing scope. No tickets or deployments.
- T3: Settle your thread once merged, verified and unwatched.
