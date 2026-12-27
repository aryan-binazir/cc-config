import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/personal_dev/pr-comments/scripts/pr_comments.py"


def comment(i, body="Check the boundary"):
    return dict(id=str(i), databaseId=i, author={"login": "bot"}, body=body,
                createdAt=str(i), updatedAt=str(i), url=f"https://example/{i}",
                isMinimized=False, path="a.py", line=3, originalLine=3)


def page(*nodes):
    return dict(nodes=list(nodes), pageInfo={"hasNextPage": False})


class Comments(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.cwd = Path(tmp.name)
        fake = self.cwd / "gh"
        fake.write_text(f"#!{sys.executable}\n" + """
import sys
from pathlib import Path
args = sys.argv[1:]
if args[:2] == ['repo', 'view']:
    print('org/repo')
elif args[:2] == ['api', 'graphql']:
    assert 'number=9' in args
    print(Path('response').read_text())
elif args[:3] == ['api', '-X', 'POST'] or args[:2] == ['pr', 'comment']:
    with open('posts', 'a') as stream:
        print(args, file=stream)
    print('{"html_url":"https://example/8"}' if args[0] == 'api' else 'https://example/9')
else:
    sys.exit('unexpected gh call')
""")
        fake.chmod(0o700)
        (self.cwd / "git").write_text("#!/bin/sh\nexit 1\n")
        (self.cwd / "git").chmod(0o700)
        self.thread = dict(id="T", isResolved=False, isOutdated=True,
                           comments=page(comment(2), comment(3)))
        self.pr = dict(number=9, title="fix 1", url="https://example/pr/9", headRefName="topic",
                       state="OPEN", headRefOid="abcde12" + "0" * 33, comments=page(comment(1)),
                       reviews=page(), reviewThreads=page(self.thread))

    def cli(self, *args, ok=True):
        data = {"repository": {"pullRequest": self.pr}}
        (self.cwd / "response").write_text(json.dumps({"data": data}))
        result = subprocess.run([sys.executable, SCRIPT, "--pr", "9", *args], cwd=self.cwd,
                                env=os.environ | {"PATH": str(self.cwd)}, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr + result.stdout)
        return result.stdout.strip()

    def test_selection_uses_previous_numbers_only(self):
        self.assertTrue(self.cli().endswith("Pick a number to discuss."))
        self.assertIn("Check the boundary", self.cli("show", "2.1"))
        self.pr["comments"]["nodes"].insert(0, comment(0))
        result = json.loads(self.cli("fix", "2.1,1", "3", "99"))
        self.assertEqual([i["id"] for i in result["selected"]], ["3", "1"])
        self.assertEqual(set(result["skipped"]), {"3", "99"})
        self.assertFalse((self.cwd / "posts").exists())

    def test_incomplete_or_wrong_target_never_selects(self):
        self.cli()
        for token in ("", ",", "1,,2", "0", "1.2.3", "all"):
            self.cli("fix", token, ok=False)
        for connection in (self.thread["comments"], self.pr["reviews"]):
            connection["pageInfo"]["hasNextPage"] = True
            self.assertIn("incomplete", self.cli("fix", ok=False))
            connection["pageInfo"]["hasNextPage"] = False
        self.pr["url"] = "https://example/other/9"
        self.cli("fix", "1", ok=False)
        self.pr["state"] = "CLOSED"
        self.cli("fix", ok=False)

    def test_decline_edit_and_fix_on_repeat_runs(self):
        self.assertEqual([i["number"] for i in json.loads(self.cli("fix"))["selected"]], ["1", "2", "2.1"])
        self.cli("reply", "2.1", "--reason", "Invalid input is rejected upstream.")
        self.thread["comments"]["nodes"].append(comment(8))
        self.cli("reply", "2.1", "--commit", "abcde12", ok=False)
        self.cli("resolve", "1", "deferred")
        self.assertEqual([i["number"] for i in json.loads(self.cli("fix"))["selected"]], ["2"])
        self.assertIn("resolution: rejected", self.cli("show", "2.1"))
        self.thread["comments"]["nodes"][1]["body"] = "New finding"
        self.assertEqual(json.loads(self.cli("fix", "2.1"))["selected"], [])
        self.assertIn("New finding", self.cli("show", "2.1"))
        self.cli()
        self.cli("reply", "2.1", "--commit", "abcde12")
        self.thread["isResolved"] = True
        self.assertEqual(json.loads(self.cli("fix"))["selected"], [])
        posts = (self.cwd / "posts").read_text()
        self.assertEqual(posts.count("comments/2/replies"), 2)
        self.assertIn("Invalid input", posts)
        self.assertIn("abcde12", posts)
        self.assertNotIn("Codex", posts)

    def test_summary_reply_and_stale_target(self):
        self.pr["reviews"] = page(comment(4) | {"state": "COMMENTED"})
        self.cli()
        self.cli("reply", "3", "--addressed", "Covered by test A")
        self.pr["comments"]["nodes"].append(comment(9))
        self.pr["comments"]["nodes"][0]["body"] = "Changed"
        self.cli("reply", "1", "--reason", "stale", ok=False)
        self.assertIn("resolution: accepted", self.cli("show", "3"))
        posts = (self.cwd / "posts").read_text()
        self.assertIn("Re: https://example/4", posts)
        self.assertNotIn("stale", posts)
        self.assertEqual([i["number"] for i in json.loads(self.cli("fix", "2,", "2.1"))["selected"]],
                         ["2", "2.1"])
        self.assertNotIn("4.", self.cli())

    def test_missing_checklist_does_not_authorize_a_retry(self):
        for _ in range(2):
            result = json.loads(self.cli("fix", "1"))
            self.assertEqual(result["selected"], [])
            self.assertIn("1", result["skipped"])
        self.cli()
        self.assertEqual(json.loads(self.cli("fix", "1"))["selected"][0]["id"], "1")

    def test_active_reply_under_minimized_parent(self):
        self.thread["comments"]["nodes"][0]["isMinimized"] = True
        candidates = json.loads(self.cli("fix"))["selected"]
        self.assertEqual([i["number"] for i in candidates], ["1", "2.1"])
        self.cli("reply", "2.1", "--addressed", "Covered by test A")
        self.assertIn("comments/2/replies", (self.cwd / "posts").read_text())

    def test_reply_does_not_authorize_unseen_changes(self):
        self.cli()
        self.thread["comments"]["nodes"][0]["body"] = "Changed"
        self.thread["comments"]["nodes"].append(comment(4))
        self.cli("reply", "1", "--reason", "Not applicable")
        self.cli("reply", "2", "--reason", "Stale", ok=False)
        result = json.loads(self.cli("fix", "2,2.2"))
        self.assertEqual(result["selected"], [])
        self.assertEqual(set(result["skipped"]), {"2", "2.2"})

    def test_deleted_thread_opener_keeps_numbers_unique(self):
        self.cli()
        self.thread["comments"]["nodes"] = [comment(i) for i in range(3, 7)]
        result = json.loads(self.cli("fix"))
        self.assertEqual([i["number"] for i in result["selected"]], ["1", "2.1", "2.2", "2.3", "2.4"])

    def test_partial_list_warns_without_reopening_handled_items(self):
        self.cli()
        self.cli("resolve", "2", "accepted")
        self.pr["reviewThreads"] = page()
        self.pr["reviewThreads"]["pageInfo"]["hasNextPage"] = True
        self.assertIn("incomplete", self.cli())
        self.pr["reviewThreads"] = page(self.thread)
        self.assertEqual(json.loads(self.cli("fix", "2"))["selected"], [])

    def test_empty_separator_and_unpushed_sha(self):
        self.cli()
        self.cli("fix", "--", ok=False)
        self.cli("reply", "1", "--commit", "deadbee", ok=False)
        self.assertFalse((self.cwd / "posts").exists())

    def test_followup_after_own_reply_becomes_opener(self):
        self.cli()
        self.cli("reply", "2", "--reason", "Covered upstream")
        self.thread["comments"]["nodes"] = [comment(8), comment(5)]
        self.assertEqual(self.cli().count("[open]"), 2)
        items = json.loads(self.cli("fix"))["selected"]
        self.assertEqual([i["id"] for i in items], ["1", "5"])
        self.assertEqual(json.loads(self.cli("fix"))["baseline"], {"1": None, "5": "T"})
