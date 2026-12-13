---
name: environment-tune-up
description: "Sync this machine with its dev environment repos."
disable-model-invocation: true
---

1. Under `~/repos`, `git pull --ff-only` each clean repo among `cc-config`, `dotfiles` and `pi-extensions`.
2. Apply every `AGENTS.md` rule and linked doc, including herdr's. Ask Ar about reserved or uncertain changes first.
3. Report every gap in one table with item, action and state (✅ synced / ⚠️ open).
