---
name: nvim
description: "Open a discussed file, location, symbol or test in Neovim only on explicit $nvim or /nvim."
disable-model-invocation: false
---

Resolve the target from trailing text or, for bare invocations, context. Prefer in order:

1. Explicit `path:line[:column]` in request or recent output.
2. Last read, quoted or discussed range.
3. Test, compiler, lint, trace or review location.
4. Symbol or text via `rg -n --hidden -g '!vendor' -g '!node_modules' -g '!.git'`.
5. Clear repo pairing (implementation/test, handler/spec).

Ask one short question listing ambiguous matches. Always use the helper, omitting unknown line/column.

```bash
repo_root=$(git rev-parse --show-toplevel 2>/dev/null || pwd)
"<skill-dir>/scripts/open_nvim_tmux.sh" "$repo_root" path/to/file 150 14
```

Silent success inside Herdr/tmux opens and focuses Neovim on the left. Confirm location. In Claude Code add `Run /ide to link nvim.` once per session.

Elsewhere relay printed commands verbatim in a bash block. If the helper offers session choices, show all and ask which. Explain only on request.
