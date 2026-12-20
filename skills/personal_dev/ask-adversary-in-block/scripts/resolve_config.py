#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML>=6.0.2"]
# ///

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import yaml

CALL_SKILLS = {"claude": "call-claude", "codex": "call-codex", "cursor-agent": "call-cursor"}


def load(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise TypeError(f"{path} must contain a YAML object")
    return data


def validate(config: dict[str, Any]) -> dict[str, Any]:
    runner = config.get("runner")
    if not isinstance(runner, str) or not runner.strip():
        raise ValueError("runner must be a non-empty string")
    if not isinstance(config.get("model"), str) or not config["model"].strip():
        raise ValueError("model must be a non-empty string")

    if "options" in config:
        unknown = config.keys() - {"runner", "model", "options"}
        options = config["options"]
        if unknown or not isinstance(options, dict) or not all(
            isinstance(k, str) and isinstance(v, (str, bool)) for k, v in options.items()
        ):
            raise ValueError("T3 requires runner, model and options mapping strings to strings or booleans")
        return config

    if runner not in CALL_SKILLS:
        raise ValueError("T3 runners require options")
    unknown = config.keys() - {"runner", "model", "effort", "reasoning_effort", "timeout_ms"}
    if unknown:
        raise ValueError(f"unknown config keys: {', '.join(sorted(unknown))}")

    if runner != "claude":
        config.pop("effort", None)
    if runner != "codex":
        config.pop("reasoning_effort", None)
    effort_key = "effort" if runner == "claude" else "reasoning_effort"
    if runner != "cursor-agent" and (
        not isinstance(config.get(effort_key), str) or not config[effort_key]
    ):
        raise ValueError(f"{effort_key} must be a non-empty string for {runner}")

    timeout_ms = config.get("timeout_ms")
    if (
        not isinstance(timeout_ms, int)
        or isinstance(timeout_ms, bool)
        or timeout_ms <= 0
    ):
        raise ValueError("timeout_ms must be a positive integer")

    return config


def resolve(skill_dir: Path, profile: str | None = None) -> dict[str, Any]:
    local = skill_dir / "ask-adversary-in-block.local.yaml"
    config = load(local if local.exists() else skill_dir / "ask-adversary-in-block.example.yaml")
    # Flat local files still select a single runner.
    if "profiles" in config or profile is not None:
        name = profile or config.get("default")
        profiles = config.get("profiles")
        if not isinstance(name, str) or not isinstance(profiles, dict) or not isinstance(profiles.get(name), dict):
            raise ValueError(f"missing adversary profile: {name}")
        config = profiles[name]

    config = validate(config)
    result = {"ok": True, "config": config, "local_exists": local.exists()}
    if "options" in config:
        result["target"] = {
            "providerInstanceId": config["runner"],
            "model": config["model"],
            "options": config["options"],
        }
    else:
        result["call_skill"] = CALL_SKILLS[config["runner"]]
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Resolve the configured adversary."
    )
    parser.add_argument("profile", nargs="?")
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    try:
        payload = resolve(Path(__file__).resolve().parents[1], args.profile)
        print(
            json.dumps(
                payload,
                indent=2 if args.pretty else None,
                sort_keys=args.pretty,
            )
        )
        return 0
    except Exception as exc:  # noqa: BLE001 - CLI boundary.
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
