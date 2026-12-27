---
name: send-it
description: Launch approved work in T3 when Ar says “send it”, “kick it off” or “same flow” during planning.
---

One Beelink thread per approved feature. Keep decisions here.

1. Resolve projects. Reuse matching launches.
2. Check T3 capabilities. Default lead and implementer to Codex `gpt-6.3-astra` (medium, standard speed, `serviceTier: "default"`), independent reviewer to `claudeAgent` `claude-opus-5-6` (xhigh). An unqualified model applies to lead and implementer. Honor role-specific overrides. Stop and report unavailable selections.
3. Start the brief with `/rocket gpt`. Include scope, example, exclusions, code pointers, acceptance scenarios, resolved roles and the contract below.
4. Call `t3_thread_launch` with the lead selection and a stable request ID per feature. Bind affected repos in isolated `amb/<slug>` worktrees from `origin/main` with `startFromOrigin: true`.
5. Verify startup, return the exact T3 link and continue planning immediately.

## Thread contract

- Override Rocket defaults for this run only. Use T3 delegates for implementation and independent review. No substitutions or settings edits.
- Follow repo gates and TDD. For UI changes capture real before/after screenshots and short recordings on phone and desktop. Verify playback and link sanitized evidence in PRs and handback.
- Review pushed heads against the brief, full diff and evidence. Fix and recheck. Report PRs, SHAs, checks, verdict and blockers.
- Leave draft PRs against main assigned to Aryan Binazir. Ask Ar about scope changes. No tickets, merge or deploy.
