"""Read-only audit of the checkout linked by dotfiles' sync_skills.py."""

import json
import os
from pathlib import Path
import runpy
import shlex
import sys

sys.dont_write_bytecode = True

try:
    import yaml
except ImportError:
    sys.exit("Ar only: provide PyYAML for python3, then rerun the wiring check")

HOME = Path.home()
REPO = HOME / "repos/cc-config"
BINARY = HOME / ".local/bin/agent-hooks"
# (instruction directory, instruction name, optional hooks file)
APPS = {
    ".claude": ("CLAUDE.md", "settings.json"),
    ".codex": ("AGENTS.md", "hooks.json"),
    ".pi/agent": ("AGENTS.md", "settings.json"),
    ".gemini": ("AGENTS.md", "config/hooks.json"),
    ".config/opencode": ("AGENTS.md", None),
    ".cursor": ("AGENTS.md", None),
}


def linked(path, target):
    try:
        return path.is_symlink() and path.resolve(strict=True) == target.resolve(strict=True)
    except (OSError, RuntimeError):
        return False


def registered(groups, matcher, args):
    for group in groups:
        pattern = group.get("matcher", "")
        tools = pattern.split("|")
        if pattern not in ("", "*") and not all(tool in tools for tool in matcher.split("|")):
            continue
        for hook in group.get("hooks", []):
            if hook.get("type") == "command" and shlex.split(hook["command"]) == [str(BINARY), *args]:
                return True
    return False


def check_hooks(path, gaps, pi):
    is_pi = path.parent == HOME / ".pi/agent"
    try:
        config = json.loads(path.read_text())
        if is_pi:
            extension = REPO / "hooks/block-agy.pi.ts"
            entries = config.get("extensions", [])
            if not extension.is_file():
                pi.append(f"Restore {extension}")
            if not isinstance(entries, list) or not any(
                isinstance(item, str) and (path.parent / Path(item).expanduser()).resolve() == extension.resolve()
                for item in entries
            ):
                pi.append(f"Add {extension} separately to extensions in {path}")
        elif path.parent == HOME / ".gemini/config":
            groups = config.get("agent-hooks", {}).get("PreToolUse", [])
            if not registered(groups, "run_command|manage_task", ["pre", "--agy"]):
                gaps.append(f"{path} missing PreToolUse pre --agy")
        else:
            events = [("PreToolUse", "pre")]
            installer = REPO / "agent-hooks/internal/install/install.go"
            if not installer.exists() or 'command("post")' in installer.read_text():
                events.append(("PostToolUse", "post"))
            for event, arg in events:
                if not registered(config.get("hooks", {}).get(event, []), "Bash", [arg]):
                    gaps.append(f"{path} missing {event} {arg}")
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError):
        (pi if is_pi else gaps).append(f"Check missing or invalid {path}")


# Only load known entry points with guarded mains. Never call their launchers.
SCRIPTS = {
    "call-claude": "call.py", "call-codex": "call.py", "call-cursor": "call.py",
    "pr-comments": "pr_comments.py", "babysit-pr": "pr-wait",
    "rocket": "resolve_config.py", "ask-adversary-in-block": "resolve_config.py",
    "verify-sandbox": "resolve_config.py", "auto-implementer": "resolve_config.py",
}


def validate(skill, path):
    config = yaml.safe_load(path.read_text())
    if config is None:
        config = {}
    if not isinstance(config, dict):
        raise ValueError
    name = skill.name
    if name not in SCRIPTS:
        return
    script = skill / "scripts" / SCRIPTS[name]
    if not script.is_file() or not script.resolve().is_relative_to(REPO.resolve()):
        raise ValueError
    resolver = runpy.run_path(str(script))
    if name == "rocket":
        if not (config.get("plan_profiles") or config.get("review_profiles")):
            raise ValueError
        selections = [(None, None)]
        selections.extend((plan, None) for plan in (config.get("plan_profiles") or {}))
        selections.extend((None, review) for review in (config.get("review_profiles") or {}))
        for plan, review in selections:
            if not resolver["resolve_profiles"](skill, plan, review)["ok"]:
                raise ValueError
    elif name == "ask-adversary-in-block":
        resolver["resolve"](skill)
        for profile in config.get("profiles", {}):
            resolver["resolve"](skill, profile)
    elif name == "auto-implementer":
        for worker in [None, *config.get("workers", {})]:
            if not resolver["resolve"](skill, worker)["ok"]:
                raise ValueError
    elif name == "pr-comments":
        resolver["load_config"]()
    elif name == "babysit-pr":
        resolver["default_bot_wait"]()
    else:
        resolver["resolve"](skill)


def main():
    links, hooks, pi, configs = [], [], [], []
    skills = sorted(p.parent for p in (REPO / "skills/personal_dev").glob("*/SKILL.md") if p.is_file())
    apps = [app for app in APPS if (HOME / app).is_dir()]
    print(f"Checking {REPO} ({len(skills)} personal skills) for {', '.join(apps)}")
    if not skills or not (REPO / "global/AGENTS.md").is_file() or not (REPO / "agent-hooks").is_dir():
        print(f"Ar: restore the live checkout at {REPO}")
        return 1
    if not apps:
        print("Ar: check HOME and installed harness directories")
        return 1
    for app in apps:
        root = HOME / app
        instruction, settings = APPS[app]
        if not linked(root / instruction, REPO / "global/AGENTS.md"):
            links.append(str(root / instruction))
        if app != ".gemini" or (root / "config").is_dir():
            folder = root / ("config/skills" if app == ".gemini" else "skills")
            links.extend(str(folder / s.name) for s in skills if not linked(folder / s.name, s))
            for link in folder.glob("*"):
                if link.is_symlink() and link.readlink().is_relative_to(REPO / "skills"):
                    if not (link / "SKILL.md").is_file() and str(link) not in links:
                        links.append(str(link))
        if settings:
            check_hooks(root / settings, hooks, pi)
    if not BINARY.is_file() or not os.access(BINARY, os.X_OK):
        hooks.append(f"{BINARY} missing or not executable")
    else:
        source = REPO / "agent-hooks"
        built = BINARY.stat().st_mtime_ns
        for path in source.rglob("*"):
            if not path.is_relative_to(source / "bin") and path.is_file() and path.stat().st_mtime_ns > built:
                hooks.append(f"{BINARY} stale compared with {path}")
                break
    for skill in skills:
        path = skill / f"{skill.name}.local.yaml"
        if not path.exists() and not path.is_symlink():
            path = skill / f"{skill.name}.example.yaml"
            if not path.exists() and skill.name not in SCRIPTS:
                continue
        try:
            validate(skill, path)
        except Exception as error:
            # Resolver and YAML exception messages can contain private values.
            configs.append(f"{path} ({type(error).__name__})")
    for problems, repair in (
        (links, "Move any conflicting non-links aside, then run sync_skills"),
        (hooks, "Run make -C ~/repos/cc-config/agent-hooks install then approve entries in Codex /hooks"),
        (pi, f"Register {REPO}/hooks/block-agy.pi.ts separately in Pi settings.json extensions per README.md"),
        (configs, "Correct the listed skill configs using their example YAML and resolver"),
    ):
        if problems:
            print(f"Ar only: {repair}")
            for problem in problems:
                print(f"  - {problem}")
    return int(bool(links or hooks or pi or configs))


if __name__ == "__main__":
    sys.exit(main())
