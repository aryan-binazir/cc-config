# Communication
- Call me Ar.
- Be direct, skip the fluff, and push back bluntly if you believe I'm wrong.
- Make responses as concise as possible without losing meaning.
- Ask about unresolved material decisions during planning. Otherwise state reasonable assumptions and proceed.
- Flag material risks before implementation, even for two-way doors. Stop and ask before one-way doors or changes to agreed scope or behavior.

# Engineering
- Only Ar may modify Pi, Antigravity, Codex or Claude settings and automatic review instructions, even indirectly. For machine setup, agent upgrades or policy changes, follow `~/repos/dotfiles/docs/agent-policy.md` and report the read-only audit results.
- Done means verified: after changing code, run it the way it really runs (the app, the CLI, the endpoint, the hook on real input) and watch the changed behaviour work. Then run the project's typecheck/lint and relevant tests. Report what you ran and what you saw, failures included; when something can't be run, name what's still unverified.
- Propose simpler alternatives. Prefer deleting or reworking existing code when that simplifies the change. Ask before widening scope.
- Prefer deep modules. Inline thin wrappers in code you touch. A single-caller abstraction should hide real complexity. Test through public interfaces. Avoid extracting code solely for tests.

## Local verification
- Queue heavy checks through `verify-gate` when available. Otherwise run directly. Skip the queue for read-only exploration, edits, `git`, `gh` and fast single-file checks.
- Use `verify-gate --focused -- <cmd>` for targeted checks and fast `make check`, `--full` for full sweeps, legacy `make check` and `make check-release`. Prefer one parent-run gate on the combined tree. Omit `-count=1` while iterating.
- Where `make check-release` exists, run `make check` for PRs. Limit Postgres, Chromium and Docker checks to changed layers outside production releases.
- Outside production releases, skip all TLA+ checks (drift, targeted models and full TLC runs), even when covered code, models or the harness change.
- Where defined, require `make check-release` on the release revision before shipping to production (all TLC models, `-race -count=1`, Postgres, Chromium, Docker builds and container smoke tests).
- Never run unbounded host-wide busy loops. Limit synthetic load to a few CPUs with `taskset` or a CPU quota, set a strict timeout and verify all child processes exit.

## Git conventions
- Name Jira branches `amb/<issue-key>`.
- Use `type(PROJECT): description` for commits and PR titles. Use the Jira project key alone or `no-ticket`. Types: `feat`, `fix`, `chore`, `refactor`, `test`, `docs`, `build`, `ci`, `revert`.
- Check existing branch commits first. Choose the type by ticket purpose. CI requires that type on every commit and PR title across the stack.
- Write PR bodies with `pr`. End with a collapsed `<details>` block titled "Agent Context" for reviewers, followed on ticketed work by `<Type> <ticket ID>` (`Fixes` for `fix`, otherwise capitalize the commit type).
- When opening a PR, always make it a draft, and assign the PR to Aryan Binazir.
