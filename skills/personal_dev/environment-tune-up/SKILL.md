---
name: environment-tune-up
description: Bring this machine's dev environment in line with the repos that define it.
disable-model-invocation: true
---

# Environment tune-up

Spec repos, in `~/repos`: `cc-config`, `dotfiles` (with its herdr `AGENTS.md`), `pi-extensions`. Their `AGENTS.md` files, and the docs they point to, are the rules for this machine's dev setup.

1. **Pull.** `git pull --ff-only` each clean spec repo.
2. **Apply.** Bring the machine in line with every rule. Ask Ar first when a rule reserves the change for Ar, or when unsure.
3. **Report.** One table: item, action, state (✅ synced / ⚠️ open). Done when every gap found has a row.
