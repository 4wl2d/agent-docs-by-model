import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1] / "tools")]
import scan  # noqa: E402
import stores  # noqa: E402

VARIABLES = ("CLAUDE_CONFIG_DIR", "CODEX_HOME", "HERMES_HOME", "GROK_HOME", "KIMI_CODE_HOME", "KENT_PERSISTENCE_ROOT")


class ScanTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name).resolve()
        self.app = stores.repo(self.home / "code/app")
        self.other = stores.repo(self.home / "code/other", "https://example.com/team/other")
        (self.app / "src").mkdir()
        stores.build(self.home, self.app, self.other)
        env = mock.patch.dict("os.environ")
        env.start()
        self.addCleanup(env.stop)
        for name in VARIABLES:
            scan.os.environ.pop(name, None)
        for name, value in (("HOME", self.home), ("TEMP_ROOTS", ("/nowhere-tmp/",)), ("TEMP_FOLDERS", ("/scratch-area/",))):
            patch = mock.patch.object(scan, name, value)
            patch.start()
            self.addCleanup(patch.stop)

    def rows(self, report, project):
        found = [p for p in report["projects"] if p["path"] == str(project)]
        return {(r["host"], r["model"]): (r["sessions"], r["subagent_sessions"]) for r in found[0]["models"]}

    def test_every_host_is_read_and_placed(self):
        report = scan.scan()
        self.assertEqual({h: e["status"] for h, e in report["hosts"].items()}, {h: "ok" for h in scan.READERS})
        self.assertEqual(self.rows(report, self.app), {
            ("claude-code", "claude-opus-5-6"): (2, 0), ("claude-code", "claude-haiku-5-5"): (0, 1),
            ("codex", "gpt-6.3-astra"): (1, 0), ("codex", "gpt-6-luna"): (1, 0), ("codex", "gpt-6.2-sol"): (0, 1),
            ("grok", "grok-4.7"): (1, 0), ("kent", "gpt-6.3-astra"): (1, 0), ("pi", "qwen3.8-27b"): (1, 0)})
        self.assertEqual(self.rows(report, self.other), {
            ("codex", "gpt-6.3-astra"): (1, 0),         # its worktree is gone; found by the git remote
            ("hermes", "muse-glimmer-1.5"): (1, 0), ("kimi", "kimi-code/k3"): (1, 0),
            ("cursor", "cursor-grok-4.6-xhigh-fast"): (1, 0), ("cursor", "claude-sonnet-5-6"): (1, 0)})
        self.assertIn("1 threads never ran a turn", report["hosts"]["codex"]["note"])
        self.assertIn("1 sessions record no folder", report["hosts"]["hermes"]["note"])

    def test_no_session_content_in_the_report(self):
        self.assertNotIn(stores.SECRET, json.dumps(scan.scan(full=True)))

    def test_period(self):
        models = {m["model"] for m in scan.scan(days=200)["models"]}
        self.assertNotIn("claude-opus-5-5", {m["model"] for m in scan.scan()["models"]})
        self.assertIn("claude-opus-5-5", models)

    def test_only_named_projects(self):
        report = scan.scan(only=[str(self.app / "src")])
        self.assertEqual([p["path"] for p in report["projects"]], [str(self.app)])
        empty = stores.repo(self.home / "code/empty")
        self.assertEqual(scan.scan(only=[str(empty)])["projects"], [{"path": str(empty), "kind": "unused", "models": []}])

    def test_one_broken_store_does_not_hide_the_others(self):
        (self.home / ".hermes/state.db").write_bytes(b"not a database, but long enough to be read as one" * 20)
        report = scan.scan()
        self.assertEqual(report["hosts"]["hermes"]["status"], "error")
        self.assertEqual(report["hosts"]["codex"]["status"], "ok")

    def test_absent_stores(self):
        with mock.patch.object(scan, "HOME", self.home / "nobody"):
            report = scan.scan()
        self.assertEqual({e["status"] for e in report["hosts"].values()}, {"absent"})
        self.assertEqual(report["projects"], [])

    def test_known_store_without_a_reader_is_named(self):
        (self.home / ".local/share/opencode").mkdir(parents=True)
        report = scan.scan()
        self.assertEqual(report["hosts"]["opencode"]["status"], "error")
        self.assertIn("no reader", report["hosts"]["opencode"]["note"])
        self.assertNotIn("opencode", scan.scan(hosts=["codex"])["hosts"])

    def test_large_transcript_is_sampled_and_says_so(self):
        filler = [stores.claude_line("claude-opus-5-6", self.app, text="x" * 4000)] * 900
        stores.write(self.home / ".claude/projects/app/big.jsonl",
                     [*filler, stores.claude_line("claude-fable-5-2", self.app)])
        report = scan.scan(hosts=["claude-code"])
        self.assertIn("1 large logs were sampled", report["hosts"]["claude-code"]["note"])
        self.assertIn(("claude-code", "claude-fable-5-2"), self.rows(report, self.app))
        self.assertEqual(scan.scan(hosts=["claude-code"], full=True)["hosts"]["claude-code"]["note"], "")

    def test_worktree_in_a_temporary_folder_counts_for_its_repository(self):
        git = ["git", "-C", str(self.app), "-c", "user.name=t", "-c", "user.email=t@example.com"]
        subprocess.run([*git, "commit", "-q", "--allow-empty", "-m", "start"], check=True)
        subprocess.run([*git, "worktree", "add", "-q", str(self.home / "scratch-area/wt")], check=True, capture_output=True)
        projects = scan.Projects()
        self.assertEqual(projects.resolve(str(self.home / "scratch-area/wt")), (str(self.app), "repo"))
        self.assertEqual(projects.resolve(str(self.home / "scratch-area/gone"))[1], "temporary")
        self.assertEqual(projects.resolve(str(self.app / "deleted/folder")), (str(self.app), "repo"))
        self.assertEqual(projects.resolve(str(self.home))[1], "home")
        self.assertEqual(projects.resolve("/nowhere/at/all")[1], "missing")


if __name__ == "__main__":
    unittest.main()
