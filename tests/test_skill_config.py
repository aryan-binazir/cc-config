from __future__ import annotations

import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

SKILLS = Path(__file__).resolve().parents[1] / "skills/personal_dev"
NAMES = (
    "call-claude", "call-codex", "ask-adversary-in-block",
    "rocket", "verify-sandbox", "pr-comments",
)


class SkillConfigTest(unittest.TestCase):
    def test_adversary_uses_example_and_passes_through_t3_options(self) -> None:
        skill = SKILLS / "ask-adversary-in-block"
        spec = importlib.util.spec_from_file_location("adversary", skill / "scripts/resolve_config.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            example = directory / "ask-adversary-in-block.example.yaml"
            example.write_text((skill / example.name).read_text())
            result = module.resolve(directory)
            self.assertFalse(result["local_exists"])
            self.assertNotIn("call_skill", result)
            self.assertEqual(result["target"], {
                "providerInstanceId": "antigravity", "model": "gemini-4-neon",
                "options": {"thought_level": "high"},
            })
            self.assertEqual(module.resolve(directory, "opus")["call_skill"], "call-claude")
            with self.assertRaisesRegex(ValueError, "profile"):
                module.resolve(directory, "typo")
            profile = {"runner": "alternate", "model": "other", "options": {"fast": False}}
            local = directory / "ask-adversary-in-block.local.yaml"
            local.write_text(yaml.safe_dump({"default": "custom", "profiles": {"custom": profile}}))
            self.assertEqual(module.resolve(directory)["target"], {
                "providerInstanceId": "alternate", "model": "other", "options": {"fast": False},
            })
            local.write_text("runner: cursor-agent\nmodel: old\ntimeout_ms: 5000")
            with self.assertRaisesRegex(ValueError, "options"):
                module.resolve(directory)
            local.write_text("runner: alternate\nmodel: other\noptions: [invalid]")
            with self.assertRaisesRegex(ValueError, "options"):
                module.resolve(directory)

    def test_headless_calls(self) -> None:
        for runner, flags in (
            ("claude", ["--permission-mode", "auto", "--model", "claude-opus-5-6", "--effort", "high", "-p"]),
            ("codex", ["--sandbox", "workspace-write", "--ask-for-approval", "on-request",
                       "-c", "approvals_reviewer=auto_review", "--model", "gpt-6.3-astra",
                       "-c", 'model_reasoning_effort="high"', "exec"]),
        ):
            with self.subTest(runner=runner), tempfile.TemporaryDirectory() as tmp:
                fake = Path(tmp) / runner
                fake.write_text('#!/bin/sh\nprintf "%s\\0" "$@"\n')
                fake.chmod(0o700)
                skill = SKILLS / f"call-{runner}"
                scripts = Path(tmp) / "scripts"
                scripts.mkdir()
                script = scripts / "call.py"
                shutil.copy(skill / "scripts/call.py", script)
                example = skill / f"{skill.name}.example.yaml"
                shutil.copy(example, tmp)
                task = "/review architecture" if runner == "claude" else "Explain the build"
                output = subprocess.check_output(
                    [sys.executable, script, task], env={"PATH": tmp}, text=True,
                )
                *args, prompt = output.rstrip("\0").split("\0")
                self.assertEqual(args, flags)
                self.assertIn(task, prompt)
                if runner == "claude":
                    self.assertTrue(prompt.startswith(task))
                self.assertIn("leave files and Git untouched", prompt)
                self.assertIn("report back", prompt)

    def test_model_effort_defaults(self) -> None:
        def check(config: dict, opus_effort: str) -> None:
            if config.get("model") == "gpt-6.2-sol":
                self.assertEqual(config["reasoning_effort"], "xhigh")
            elif config.get("model") == "claude-opus-5-6":
                self.assertEqual(config["effort"], opus_effort)
            for value in config.values():
                if isinstance(value, dict):
                    check(value, opus_effort)
                elif isinstance(value, list):
                    for item in value:
                        if isinstance(item, dict):
                            check(item, opus_effort)

        for name in ("ask-adversary-in-block", "rocket"):
            with self.subTest(skill=name):
                check(
                    yaml.safe_load((SKILLS / name / f"{name}.example.yaml").read_text()),
                    "xhigh" if name == "rocket" else "high",
                )

    def test_rocket_lists_review_profiles_by_runner(self) -> None:
        spec = importlib.util.spec_from_file_location(
            "rocket_config", SKILLS / "rocket/scripts/resolve_config.py",
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory / "rocket.example.yaml").write_text(
                (SKILLS / "rocket/rocket.example.yaml").read_text()
            )
            result = module.resolve_profiles(directory, None, None)
            (directory / "rocket.local.yaml").write_text(
                "review_profiles: {old: {reviewers: [{runner: cursor-agent}]}}"
            )
            rejected = module.resolve_profiles(directory, None, "old")
            self.assertFalse(rejected["ok"])
            self.assertIn("reviewers[0].runner", rejected["errors"][0])
        self.assertEqual(result["review_profiles"], {"sol": ["codex"], "opus": ["claude"]})

    def test_rocket_babysit_preference(self) -> None:
        spec = importlib.util.spec_from_file_location(
            "rocket_config", SKILLS / "rocket/scripts/resolve_config.py",
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            config = yaml.safe_load((SKILLS / "rocket/rocket.example.yaml").read_text())
            local = directory / "rocket.local.yaml"
            config["defaults"]["babysit"] = False
            local.write_text(yaml.safe_dump(config))
            for profile in (None, "gpt", "claude"):
                result = module.resolve_profiles(directory, profile, None)
                self.assertTrue(result["ok"], result["errors"])
                self.assertIs(result["defaults"]["babysit"], False)

            local.write_text('defaults: {babysit: "false"}')
            result = module.resolve_profiles(directory, None, None)
            self.assertFalse(result["ok"])
            self.assertIn("defaults.babysit", result["errors"][0])

    def test_local_selection_and_missing_local_fallback(self) -> None:
        for name in NAMES:
            with self.subTest(skill=name), tempfile.TemporaryDirectory() as tmp:
                directory = Path(tmp)
                filename = (
                    "call.py" if name.startswith("call-") else
                    "pr_comments.py" if name == "pr-comments" else "resolve_config.py"
                )
                spec = importlib.util.spec_from_file_location(
                    name.replace("-", "_"), SKILLS / name / "scripts" / filename,
                )
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                example = directory / f"{name}.example.yaml"
                local = directory / f"{name}.local.yaml"
                if name == "rocket":
                    baseline = {"defaults": {"marker": "example", "extra": 1}}
                    selected = {"defaults": {"marker": "local"}}
                    resolve = lambda module=module, directory=directory: module.resolve_profiles(directory, None, None)["defaults"]
                    expected = selected["defaults"] | {"babysit": True}
                    fallback = baseline["defaults"] | {"babysit": True}
                elif name == "ask-adversary-in-block":
                    baseline = yaml.safe_load((SKILLS / name / example.name).read_text())
                    selected = {"runner": "codex", "model": "local", "reasoning_effort": "high", "timeout_ms": 5000}
                    resolve = lambda module=module, directory=directory: module.resolve(directory)["config"]
                    expected, fallback = selected, baseline["profiles"][baseline["default"]]
                elif name == "pr-comments":
                    baseline = {"agent": "Example", "sweep_days": 99}
                    selected = {"agent": "Local"}
                    module.SKILL_DIR = directory
                    resolve = module.load_config
                    expected = selected | {"state_dir": "_scratch/pr_reviews", "sweep_days": 7}
                    fallback = baseline | {"state_dir": "_scratch/pr_reviews"}
                else:
                    baseline = yaml.safe_load((SKILLS / name / example.name).read_text())
                    selected = baseline | {"runtime" if name == "verify-sandbox" else "model": "local"}
                    resolve = lambda module=module, directory=directory: module.resolve(directory)[0]
                    expected, fallback = selected, baseline
                with patch.dict(os.environ, {}, clear=True):
                    example.write_text(yaml.safe_dump(baseline))
                    self.assertEqual(resolve(), fallback)
                    local.write_text(yaml.safe_dump(selected))
                    example.write_text("broken: [")
                    self.assertEqual(resolve(), expected)
                    local.write_text("broken: [")
                    example.write_text(yaml.safe_dump(baseline))
                    with self.assertRaises(yaml.YAMLError):
                        resolve()
                    if name not in ("rocket", "pr-comments"):
                        local.write_text("{}")
                        with self.assertRaises(ValueError):
                            resolve()

    def test_sandbox_environment_overrides_selected_file(self) -> None:
        spec = importlib.util.spec_from_file_location(
            "sandbox_config", SKILLS / "verify-sandbox/scripts/resolve_config.py",
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {}, clear=True):
            directory = Path(tmp)
            local = directory / "verify-sandbox.local.yaml"
            local.write_text((SKILLS / "verify-sandbox/verify-sandbox.example.yaml").read_text())
            with patch.dict(os.environ, {"SBX_POSTGRES_VERSION": "19"}):
                config, files, _ = module.resolve(directory)
            self.assertEqual(config["postgres_version"], "19")
            self.assertEqual(files, [local])


if __name__ == "__main__":
    unittest.main()
