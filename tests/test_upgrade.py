"""Projects that an earlier version of the format set up, with a variant for each vendor and level."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(Path(__file__).resolve().parent), str(REPO / "tools")]
import check  # noqa: E402
import install  # noqa: E402
import sync  # noqa: E402
import test_tools  # noqa: E402

SKILL = '---\nname: tag-release\ndescription: "Tag a release."\n---\n\nFor {}.\n'


class Upgrade(test_tools.CommandLineTest):
    """Only the cases below; the inherited ones run in test_tools."""

    def setUp(self):
        super().setUp()
        self.old = {".agents/models/claude-opus.md": "# Notes\n\nRun `make old-check`.\n", ".agents/models/grok.md": "# Notes\n\n{{slot}}\n",
                    ".agents/format/grok/guide.md": "Grok guide\n", ".agents/format/kimi/guide.md": "Kimi guide\n",
                    ".agents/skill-sources/write-agent-docs/contract.md": "Contract\n", ".agents/skill-sources/write-agent-docs/grok.md": "Old\n",
                    ".agents/skill-sources/tag-release/contract.md": "Contract\n", "AGENTS.md": "# App\n\nUse tabs.\n"}
        self.old.update({f".agents/skill-sources/tag-release/{v}.md": SKILL.format(v) for v in ("claude-opus", "grok", "kimi", "local-small")})
        for name, text in self.old.items():
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_text(text)
        came = [n for n in self.old if "/format/" in n or "/write-agent-docs/" in n]
        self.manifest = {
            "source": {}, "scope": "project", "fallback": "local-small", "variants": {},
            "hosts": {"claude-code": ["claude-opus"], "grok": ["grok"], "kimi": ["kimi"], "pi": ["local-small"]},
            "installed": {n[len(".agents/"):]: sync.digest(self.old[n]) for n in came},
            "created": {".agents/models/claude-opus.md": sync.digest("the empty template"), ".agents/models/grok.md": sync.digest(self.old[".agents/models/grok.md"])},
            "generated": {}}
        (self.root / ".agents/agent-docs.json").write_text(json.dumps(self.manifest))

    def test_everything_that_the_project_wrote_is_kept_and_named(self):
        (self.root / ".agents/format/kimi/guide.md").write_text("Kimi guide, changed here\n")
        self.assertIn("run its install again", self.errors()[0])
        written, _, problems = install.install(self.root, {})
        self.assertIn(".agents/skill-sources/tag-release/stepwise.md (was grok.md)", written)
        config = json.loads(self.read(".agents/agent-docs.json"))
        self.assertEqual(config["hosts"], {"claude-code": ["claude-opus"], "grok": ["stepwise"], "kimi": ["stepwise"], "pi": ["scripted"]})
        self.assertEqual({"fallback", "variants"} & set(config), set())
        tree = self.tree()
        for name in (".agents/format/grok/guide.md", ".agents/skill-sources/write-agent-docs/contract.md", ".agents/skill-sources/write-agent-docs/grok.md",
                     ".agents/models/grok.md", ".agents/skill-sources/tag-release/grok.md"):
            self.assertNotIn(name, tree)
        self.assertEqual(self.read(".agents/models/claude-opus.old.md"), self.old[".agents/models/claude-opus.md"])
        self.assertEqual(self.read(".agents/models/claude-opus.md"), install.notes_for("claude-opus"))
        source = ".agents/skill-sources/tag-release/"
        self.assertEqual([self.read(f"{source}{n}.md") for n in ("claude-opus", "stepwise", "kimi", "scripted")],
                         [SKILL.format(n) for n in ("claude-opus", "grok", "kimi", "local-small")])
        self.assertEqual(self.read(source + "contract.md"), "Contract\n")
        for name in (".agents/models/claude-opus.old.md", source + "kimi.md", ".agents/format/kimi/guide.old.md"):
            self.assertEqual(len([p for p in problems if p.startswith(name + ":")]), 1, problems)
        self.assertEqual(len(problems), 3)

    def test_the_result_can_be_finished_and_a_second_install_is_quiet(self):
        install.install(self.root, {})
        (self.root / ".agents/models/claude-opus.old.md").unlink()
        (self.root / ".agents/skill-sources/tag-release/kimi.md").unlink()
        self.assertTrue(any("tag-release/contract.md: is not named after a grade" in w for w in check.check_project(self.root).warnings))
        (self.root / ".agents/skill-sources/tag-release/contract.md").unlink()
        self.assertEqual(install.install(self.root, {}), ([], [], []))
        (self.root / "AGENTS.md").write_text("# App\n\n## Commands\n\n- Full check: `make test`. Passes when it ends with `OK`.\n\n"
                                             "## Where to look\n\n- Tagging: skill `tag-release`\n\n## Done\n\n- The full check passes.\n")
        sync.sync(self.root)
        report = check.check_project(self.root)
        self.assertEqual((report.errors, report.warnings), ([], []))

    def test_an_upgrade_that_broke_off_loses_nothing(self):
        install.install(self.root, {})
        (self.root / ".agents/agent-docs.json").write_text(json.dumps(self.manifest))     # as git or a broken run would leave it
        install.install(self.root, {})
        self.assertEqual(self.read(".agents/models/claude-opus.old.md"), self.old[".agents/models/claude-opus.md"])
        self.assertFalse((self.root / ".agents/models/claude-opus.old-2.md").exists())

    def test_changed_files_of_the_earlier_version_are_put_aside(self):
        skill, tool, form = ".agents/skill-sources/write-agent-docs/claude-opus.md", ".agents/tools/notes.py", ".agents/format/docs.md"
        for name in (skill, tool, form):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_text("changed here\n")
            self.manifest["installed"][name[len(".agents/"):]] = "0"
        router = self.root / ".agents/skills/tag-release/versions/grok.md"
        router.parent.mkdir(parents=True)
        router.write_text("changed here\n")
        self.manifest["generated"] = {router.relative_to(self.root).as_posix(): "0"}
        (self.root / ".agents/agent-docs.json").write_text(json.dumps(self.manifest))
        _, kept, problems = install.install(self.root, {})
        self.assertEqual(kept, [])
        warned = [w.split(": ")[0] for w in check.check_project(self.root).warnings if "put aside by an upgrade" in w]
        self.assertEqual(warned, [".agents/format/docs.old.md", ".agents/tools/notes.old.py"])
        for name in (skill.replace(".md", ".old.md"), tool.replace(".py", ".old.py"), form.replace(".md", ".old.md"), ".agents/skills/tag-release/versions/grok.md"):
            self.assertEqual(self.read(name), "changed here\n")
            self.assertEqual(len([p for p in problems if p.startswith(name)]), 1, problems)
        self.assertEqual(self.read(tool), (REPO / "tools/notes.py").read_text())
        self.assertEqual(self.read(".claude/skills/write-agent-docs/SKILL.md"), (REPO / "skills/write-agent-docs/outcome.md").read_text())
        self.assertTrue(any("versions/grok.md was edited" in e for e in self.errors()))      # said again until the file is gone

    def test_what_git_still_holds_needs_no_question(self):
        for command in (["add", "-A"], ["-c", "user.name=a", "-c", "user.email=a@example.com", "commit", "-qm", "old"]):
            subprocess.run(["git", "-C", str(self.root), *command], check=True)
        _, _, problems = install.install(self.root, {})
        self.assertIn("git still holds it as it was", next(p for p in problems if "claude-opus.old.md" in p))

    def test_versions_under_earlier_names_without_a_manifest(self):
        shutil.rmtree(self.root / ".agents/models")
        (self.root / ".agents/agent-docs.json").unlink()
        install.install(self.root, {"claude-code": ["claude-opus"], "pi": ["scripted"]})
        source = ".agents/skill-sources/tag-release/"
        self.assertEqual(self.read(source + "scripted.md"), SKILL.format("local-small"))
        self.assertEqual(self.read(source + "stepwise.md"), SKILL.format("grok"))

    def test_plan_says_so_and_warns_about_old_skills_in_the_home_folder(self):
        shutil.copytree(self.root / ".agents", self.root.parent / ".agents")
        out = self.run_tool("plan")[1]
        self.assertIn("grok: stepwise", out)
        self.assertIn("set up by an earlier version of the format", out)
        self.assertIn("the rollout skills in your home folder are of an earlier version", out)
        (self.root.parent / ".agents/agent-docs.json").write_text("<<<")
        code, out, _ = self.run_tool("plan")
        self.assertEqual((code, "is damaged" in out), (0, True))        # a broken home folder does not stop a project

    def test_earlier_names_are_taken_on_the_command_line(self):
        shutil.rmtree(self.root / ".agents")
        self.assertEqual(self.run_tool("install", "--variant", "kimi=kimi")[0], 0)
        self.assertEqual(json.loads(self.read(".agents/agent-docs.json"))["hosts"], {"kimi": ["stepwise"]})

    def test_uninstall_of_an_earlier_version(self):
        removed, left = install.uninstall(self.root)
        self.assertIn(".agents/format/grok/guide.md", removed)
        self.assertIn(".agents/models/claude-opus.md", left)
        self.assertEqual(self.read("AGENTS.md"), self.old["AGENTS.md"])


for _name in [n for n in dir(test_tools.CommandLineTest) if n.startswith("test_") and n not in vars(Upgrade)]:
    setattr(Upgrade, _name, None)


if __name__ == "__main__":
    unittest.main()
