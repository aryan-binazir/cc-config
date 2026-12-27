import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class WiringTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.repo = self.home / "repos/cc-config"
        self.rocket = self.repo / "skills/personal_dev/rocket"
        shutil.copytree(ROOT / "skills/personal_dev/rocket", self.rocket,
                        ignore=shutil.ignore_patterns("*.local.yaml", "__pycache__"))
        self.local = self.rocket / "rocket.local.yaml"
        self.extension = self.repo / "hooks/block-agy.pi.ts"
        self.source = self.repo / "agent-hooks/main.go"
        instructions = self.repo / "global/AGENTS.md"
        self.binary = self.home / ".local/bin/agent-hooks"
        for path in (instructions, self.extension, self.source, self.binary):
            path.parent.mkdir(parents=True)
            path.touch()
        self.binary.chmod(0o755)
        for app in (".claude", ".codex", ".gemini", ".pi/agent", ".config/opencode"):
            root = self.home / app
            skills = (root / "config" if app == ".gemini" else root) / "skills"
            skills.mkdir(parents=True)
            (skills / "rocket").symlink_to(self.rocket)
            (root / ("CLAUDE.md" if app == ".claude" else "AGENTS.md")).symlink_to(instructions)
        self.pi = self.home / ".pi/agent/settings.json"
        self.pi.write_text(json.dumps({"extensions": [str(self.extension)]}))

        def group(arg, matcher="Bash"):
            return [{"matcher": matcher, "hooks": [
                {"type": "command", "command": f"'{self.binary}' {arg}"}]}]

        self.codex = self.home / ".codex/hooks.json"
        for path in (self.codex, self.home / ".claude/settings.json"):
            path.write_text(json.dumps({"hooks": {
                "PreToolUse": group("pre"), "PostToolUse": group("post")}}))
        (self.home / ".gemini/config/hooks.json").write_text(json.dumps({
            "agent-hooks": {"PreToolUse": group("pre --agy", "run_command|manage_task")}}))

    def check(self, code):
        result = subprocess.run([sys.executable, ROOT / "scripts/check_wiring.py"],
                                env={"HOME": str(self.home), "PATH": ""}, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.assertEqual(result.returncode, code, result.stdout)
        return result.stdout

    def test_partial_local_and_absent_cursor(self):
        self.local.write_text("review_profiles: {only: {reviewers: []}}")
        self.check(0)
        self.assertFalse(list(self.home.rglob("__pycache__")))

    def test_local_overrides_valid_example(self):
        self.check(0)
        for data in ("private-value: [", "defaults: {plan_profile: private-value}",
                     "plan_profiles: {private-value: {checkout: bad}}",
                     "review_profiles: {private-value: {reviewers: [{runner: bad}]}}"):
            with self.subTest(data=data):
                self.local.write_text(data)
                output = self.check(1)
                self.assertIn(str(self.local), output)
                self.assertNotIn("private-value", output)

    def test_expanded_matchers_and_wrong_command(self):
        agy = self.home / ".gemini/config/hooks.json"
        agy.write_text(agy.read_text().replace("run_command|manage_task",
                       "run_command|manage_task|call_mcp_tool|mcp_t3[-_]code_pull_request_create"))
        self.codex.write_text(self.codex.read_text().replace("Bash", "Bash|mcp__t3[-_]code__pull_request_create"))
        self.check(0)
        self.codex.write_text(self.codex.read_text().replace("post", "pre"))
        self.assertIn("PostToolUse", self.check(1))

    def test_other_installed_resolvers(self):
        for name in ("call-claude", "call-codex", "verify-sandbox", "pr-comments",
                     "ask-adversary-in-block", "babysit-pr"):
            skill = self.rocket.parent / name
            shutil.copytree(ROOT / "skills/personal_dev" / name, skill,
                            ignore=shutil.ignore_patterns("*.local.yaml", "__pycache__"))
            for folder in self.home.rglob("skills"):
                if folder != skill.parent.parent:
                    (folder / name).symlink_to(skill)
        self.check(0)
        local = self.rocket.parent / "pr-comments/pr-comments.local.yaml"
        local.write_text("# use defaults")
        self.check(0)
        local.write_text("provider: private-value")
        output = self.check(1)
        self.assertIn(str(local), output)
        self.assertNotIn("private-value", output)

    def test_multiple_gaps_and_decoy_registration(self):
        for name in (".config/opencode/AGENTS.md", ".gemini/config/skills/rocket"):
            link = self.home / name
            link.unlink()
            link.symlink_to(self.home / ("missing" if name.endswith("md") else "repos"))
        self.pi.write_text('{"extensions": []}')
        self.codex.write_text(json.dumps({"description": str(self.binary)}))
        os.utime(self.binary, (1, 1))
        output = self.check(1)
        for expected in ("opencode/AGENTS.md", ".gemini/config/skills/rocket", "sync_skills",
                         "stale", "make -C", "/hooks", "extensions", str(self.extension)):
            self.assertIn(expected, output)

    def test_missing_binary_and_malformed_settings(self):
        self.binary.unlink()
        self.pi.write_text("private-value")
        output = self.check(1)
        self.assertIn(str(self.binary), output)
        self.assertIn(str(self.pi), output)
        self.assertIn(str(self.extension), output)
        self.assertIn("extensions", output)
        self.assertNotIn("private-value", output)

    def test_retired_skill_and_independent_link(self):
        folder = self.home / ".claude/skills"
        (folder / "unrelated").symlink_to(self.home / "outside")
        self.check(0)
        (folder / "retired").symlink_to(self.rocket.parent / "retired")
        self.assertIn("retired", self.check(1))

    def test_null_profile_map(self):
        self.local.write_text("plan_profiles:\nreview_profiles: {only: {reviewers: []}}")
        self.check(0)

    def test_pre_only_installer_and_shared_matcher(self):
        installer = self.repo / "agent-hooks/internal/install/install.go"
        installer.parent.mkdir(parents=True)
        installer.write_text('upsert(hooks, "PreToolUse", command("pre"))')
        self.binary.touch()
        config = json.loads(self.codex.read_text())
        del config["hooks"]["PostToolUse"]
        config["hooks"]["PreToolUse"][0]["matcher"] = "*"
        self.codex.write_text(json.dumps(config))
        self.check(0)
