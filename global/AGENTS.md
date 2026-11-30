# Communication
- Call me Ar.
- Be direct, skip the fluff, and push back bluntly if you believe I'm wrong.
- Make responses as concise as possible without losing meaning.
- Ask questions during planning. During execution, make reasonable assumptions and state them.
- If a decision is a one-way door, i.e. going through it would be exceptionally hard to back out of, or changes user-facing behavior/scope, stop and ask. Two-way doors present far less risk to merge, since they can easily be reverted.

# Engineering
- Done means verified: after changing code, run it the way it really runs (the app, the CLI, the endpoint, the hook on real input) and watch the changed behaviour work. Then run the project's typecheck/lint and relevant tests. Report what you ran and what you saw, failures included; when something can't be run, name what's still unverified.
- Prefer the simplest solution that works. If you see a simpler approach than what I asked for, propose it.
- When a feature would bolt onto the side of existing code, check whether deleting code or reworking the abstraction fits better. Do it when it stays inside the task; propose it when it widens the scope.
- Prefer few deep modules over many shallow ones: simple interfaces hiding complex implementations. A wrapper, helper, or layer that barely simplifies what it wraps belongs inline, in code the task already touches.
- Don't extract code just to make it testable, and don't add an abstraction for a single caller — test through the module's real interface, and add the layer when a second consumer actually exists.

## Git conventions
- Branches for Jira-backed work should be named `amb/XXXX-XXX`, where `XXXX-XXX` is the Jira issue key.
- Commit message format: `type(PROJECT): description` (e.g. `fix(BBA): Added logging package`). Use only the Jira project key, not the full ticket key. Types: `feat`, `fix`, `chore`, `refactor`, `test`, `docs`, `build`, `ci`, `revert`. If there is no ticket, use `type(no-ticket): description`.
  - The ticket's overall purpose sets the type, and it stays the same across every commit and the PR title for that ticket, because CI checks it. A stack is one larger change split for review, so a `refactor` commit inside a `feat` ticket is still `feat`. Check existing commits on the branch before committing.
- Use the pr skill when creating pull requests.
- If ticketed, end the PR body with `<Type> <ticket ID>` (`Fixes` for `fix`, otherwise capitalize the commit type).
- PR descriptions use this structure. Testing is optional — omit if not applicable:
  ### Problem
  ### Changes
  ### Decisions
  ### Testing
  How it was tested, or how to test it.
  Follow this with a collapsed `<details>` block titled "Agent Context" containing any detailed context an agent would find helpful when reviewing the PR. Make this block as thorough/verbose as needed to help future agents understand our context.
- When opening a PR, always make it a draft, and assign the PR to Aryan Binazir.
