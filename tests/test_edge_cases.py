"""Damaged, linked, encoded and unusual input: nothing a person wrote may be lost."""
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(Path(__file__).resolve().parent), str(REPO / "tools")]
import check  # noqa: E402
import install  # noqa: E402
import registry  # noqa: E402
import scan  # noqa: E402
import stores  # noqa: E402
import sync  # noqa: E402
import test_scan  # noqa: E402
import test_tools  # noqa: E402

GIT = ("-c", "user.name=t", "-c", "user.email=t@example.com")


def git(folder, *args):
    return subprocess.run(["git", "-C", str(folder), *GIT, *args], check=True, capture_output=True, text=True).stdout


class TextIsKept(test_tools.Project):
    def test_lines_written_into_a_marked_block_move_below_it(self):
        self.install({"claude-code": ["claude-opus", "claude-haiku"], "codex": ["gpt-astra"]})
        before = {name: self.read(name) for name in ("AGENTS.md", "CLAUDE.md")}
        for name, line in (("AGENTS.md", "- Never touch prod."), ("CLAUDE.md", "@docs/release-rules.md")):
            (self.root / name).write_text(before[name].replace(sync.END, f"{line}\n\nSecond part.\n{sync.END}"))
        self.assertIn("AGENTS.md (lines written into the marked block move below it): is out of date; run sync.py", self.errors())
        changed, problems = sync.sync(self.root)
        self.assertEqual((len(changed), problems), (2, []))
        for name, line in (("AGENTS.md", "- Never touch prod."), ("CLAUDE.md", "@docs/release-rules.md")):
            self.assertEqual(self.read(name).count(line), 1)
            self.assertIn(f"{sync.END}\n\n{line}\n\nSecond part.\n", self.read(name))
        self.assertEqual(sync.sync(self.root), ([], []))
        (self.root / "CLAUDE.md").write_text(before["CLAUDE.md"].replace(sync.END, f"- Mine.\n{sync.END}"))
        install.uninstall(self.root)
        self.assertEqual(self.read("CLAUDE.md"), "@AGENTS.md\n\n- Mine.\n")

    def test_what_was_added_to_a_generated_line_is_kept(self):
        self.install({"claude-code": ["claude-opus", "claude-haiku"], "codex": ["gpt-astra"]})
        text = self.read("CLAUDE.md").replace("skip this section. Your", "skip this section. Never push without asking Dana. Your")
        text = text.replace(sync.END, f"- Reviews run on Haiku, always in plan mode: `.agents/models/claude-haiku.md`\n{sync.END}")
        (self.root / "CLAUDE.md").write_text(text)
        sync.sync(self.root)
        kept = self.read("CLAUDE.md").split(sync.END)[1]
        self.assertEqual(kept.strip(), "Never push without asking Dana.\n\n- Reviews run on Haiku, always in plan mode: `.agents/models/claude-haiku.md`")
        self.assertEqual(sync.sync(self.root), ([], []))

    def test_a_block_that_a_formatter_wrapped_is_written_again_and_nothing_else(self):
        self.install({"claude-code": ["claude-opus", "claude-haiku"], "codex": ["gpt-astra"]})
        for name in ("AGENTS.md", "CLAUDE.md"):
            before = self.read(name)
            wrapped = sync.BLOCK.sub(lambda block: "\n".join(
                textwrap.fill(line, 60, break_long_words=False, break_on_hyphens=False, subsequent_indent="  " if line.startswith("- ") else "")
                for line in block.group(0).splitlines()), before)
            self.assertNotEqual(wrapped, before)
            (self.root / name).write_text(wrapped)
            self.assertEqual(sync.sync(self.root), ([name], []))
            self.assertEqual(self.read(name), before)

    def test_a_second_block_from_a_merge_is_taken_out(self):
        self.install({"codex": ["gpt-astra"]})
        text = self.read("AGENTS.md")
        block = sync.BLOCK.search(text).group(0)
        (self.root / "AGENTS.md").write_text(text + "\n" + block.replace(sync.END, f"- Never touch prod.\n{sync.END}") + "\n")
        both = self.read("AGENTS.md")
        sync.sync(self.root)
        self.assertEqual((self.read("AGENTS.md").count(sync.BEGIN), self.read("AGENTS.md").count("- Never touch prod.")), (1, 1))
        self.assertEqual(sync.sync(self.root), ([], []))
        (self.root / "AGENTS.md").write_text(both)
        install.uninstall(self.root)
        self.assertEqual(self.read("AGENTS.md").count("- Never touch prod."), 1)

    def test_every_line_of_a_block_is_known_as_written_by_the_tool(self):
        earlier = ["The rules above are the same for every model. How to work with them differs, and is written per model in `.agents/models/`.",
                   "If notes for your model are not in your context yet, run `python3 .agents/tools/notes.py` once before the first edit. It prints the "
                   "file for the model that is running. If your system prompt names your exact model id, add `--model ID`.",
                   "For Claude models only. Your exact model ID is in your system prompt. Read the one matching file before the first edit:",
                   "- Claude Opus (claude-opus-*): `.agents/models/claude-opus.md`",
                   "- small hosted models (flash, mini, nano, lite): `.agents/models/hosted-light.md`",
                   "- any other hosted model: `.agents/models/hosted-standard.md`"]
        text = f"{sync.BEGIN}\n" + "\n".join(earlier) + f"\n{sync.END}\n"
        self.assertEqual(sync.added(text), "")
        for hosts in ({"claude-code": ["claude-opus"]}, {"claude-code": ["claude-opus", "stepwise"]}):
            self.install(hosts)
            for name in ("AGENTS.md", "CLAUDE.md"):
                self.assertEqual(sync.added(sync.BLOCK.search(self.read(name)).group(0)), "")
        for label in (entry["label"] for entry in registry.VARIANTS.values()):
            self.assertEqual(sync.added(f"- {label}: `.agents/models/x.md`"), "")

    def agents(self, text):
        (self.root / "AGENTS.md").write_text(text)

    def test_stray_markers(self):
        rule = "- Never drop table users."
        for name, text in (("begin only", f"# App\n{sync.BEGIN}\n{rule}\n"), ("end only", f"# App\n{sync.END}\n{rule}\n"),
                           ("end first", f"# App\n{sync.END}\n{rule}\n{sync.BEGIN}\n"),
                           ("in a rule", f"# App\n- Keep `{sync.BEGIN}` as it is.\n{rule}\n")):
            with self.subTest(name):
                self.agents(text)
                self.install({"codex": ["gpt-astra"]})
                sync.sync(self.root)
                self.assertIn(rule, self.read("AGENTS.md"))
                self.assertEqual(any("marker" in e for e in self.errors()), name != "in a rule")
                install.uninstall(self.root)
                self.assertEqual(self.read("AGENTS.md").split(), text.split())

    def test_line_ends_and_encoding(self):
        (self.root / "AGENTS.md").write_bytes("# App\r\n\r\nUse tabs – always.\r\n".encode())
        (self.root / "CLAUDE.md").write_bytes(b"Claude line.\r\n")
        before = (self.root / "AGENTS.md").read_bytes()
        self.install({"claude-code": ["claude-opus"]})
        after = (self.root / "AGENTS.md").read_bytes()
        self.assertTrue(after.startswith(before))
        self.assertEqual(after.count(b"\n"), after.count(b"\r\n"))
        self.assertFalse(any("AGENTS.md: is out of date" in e for e in self.errors()))
        install.uninstall(self.root)
        self.assertEqual((self.root / "AGENTS.md").read_bytes(), before)

    def test_file_that_is_not_utf8_stops_before_the_first_write(self):
        (self.root / "AGENTS.md").write_bytes(b"# Caf\xe9\n")
        with self.assertRaises(SystemExit) as stopped:
            install.install(self.root, {"codex": ["gpt-astra"]})
        self.assertIn("not UTF-8", str(stopped.exception))
        self.assertFalse((self.root / ".agents").exists())

    def test_check_names_a_file_that_is_not_utf8(self):
        self.install({"codex": ["gpt-astra"]})
        (self.root / "AGENTS.md").write_bytes(b"# Caf\xe9\n")
        self.assertIn("not UTF-8", self.errors()[-1])

    def test_checkout_with_converted_line_ends_is_no_edit(self):
        self.install({"codex": ["gpt-astra"], "claude-code": ["claude-opus"]})
        test_tools.fill(self.root)
        for path in self.root.rglob("*.md"):
            path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(self.errors(), [])
        self.assertEqual(sync.sync(self.root), ([], []))

    def test_uninstall_leaves_edited_files_and_the_import(self):
        (self.root / "CLAUDE.md").write_text("- Use plan mode.\n")
        self.agents("# App\n\n- Ask before deploying.\n")
        self.install({"claude-code": ["claude-opus"]})
        edited = [".agents/format/docs.md", ".claude/skills/write-agent-docs/SKILL.md", ".agents/models/claude-opus.md"]
        for name in edited:
            (self.root / name).write_text(self.read(name) + "mine\n")
        _, left = install.uninstall(self.root)
        self.assertEqual(sorted(n for n in left if not n.startswith("CLAUDE.md")), sorted(edited))
        self.assertEqual(self.read("CLAUDE.md"), "@AGENTS.md\n\n- Use plan mode.\n")

    def test_uninstall_removes_an_untouched_template(self):
        before = self.tree()
        self.install({"codex": ["gpt-astra"], "claude-code": ["claude-opus"]})
        install.uninstall(self.root)
        self.assertEqual(self.tree(), before)
        self.assertFalse((self.root / ".agents").exists())

    def test_removed_source_keeps_an_edited_generated_file(self):
        self.install({"codex": ["gpt-astra"]})
        test_tools.InstallTest.own_skill(self)
        sync.sync(self.root)
        made = self.root / ".agents/skills/tag-release/SKILL.md"
        made.write_text("edited\n")
        shutil.rmtree(self.root / ".agents/skill-sources/tag-release")
        sync.sync(self.root)
        self.assertEqual(made.read_text(), "edited\n")
        self.assertFalse((made.parent / "scripts").exists())

    def test_uncommitted_docs_are_copied_first(self):
        self.agents("# App\n")
        git(self.root, "add", "AGENTS.md")
        git(self.root, "commit", "-q", "-m", "start")
        self.assertEqual(install.save_copies(self.root), "")
        self.agents("# App\n\nNot committed.\n")
        folder = install.save_copies(self.root)
        self.addCleanup(shutil.rmtree, folder)
        self.assertEqual((Path(folder) / "AGENTS.md").read_text(), "# App\n\nNot committed.\n")

    def test_uncommitted_docs_behind_a_link_are_copied_too(self):
        (self.root / "docs").mkdir()
        (self.root / "docs/agents.md").write_text("# App\n")
        (self.root / "AGENTS.md").symlink_to("docs/agents.md")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "start")
        self.assertEqual(install.save_copies(self.root), "")
        self.agents("# App\n\nNot committed.\n")
        folder = install.save_copies(self.root)
        self.addCleanup(shutil.rmtree, folder)
        self.assertEqual((Path(folder) / "AGENTS.md").read_text(), "# App\n\nNot committed.\n")


class Links(test_tools.Project):
    def test_uninstall_takes_the_blocks_out_through_links(self):
        (self.root / "docs").mkdir()
        for name, target in (("AGENTS.md", "docs/agents.md"), ("CLAUDE.md", "docs/claude.md")):
            (self.root / target).write_text("# Ours\n")
            (self.root / name).symlink_to(target)
        self.install({"claude-code": ["claude-opus"]})
        self.assertIn("agent-docs:begin", self.read("docs/claude.md"))
        _, left = install.uninstall(self.root)
        self.assertEqual((self.read("docs/agents.md"), self.read("docs/claude.md")), ("# Ours\n", "@AGENTS.md\n\n# Ours\n"))
        self.assertTrue((self.root / "AGENTS.md").is_symlink() and (self.root / "CLAUDE.md").is_symlink())
        self.assertEqual(left, ["CLAUDE.md: your lines, and an import of AGENTS.md"])

    def test_uninstall_where_one_doc_is_a_link_to_the_other(self):
        (self.root / "AGENTS.md").write_text("# Ours\n")
        (self.root / "CLAUDE.md").symlink_to("AGENTS.md")
        self.install({"claude-code": ["claude-opus"]})
        self.assertEqual(install.uninstall(self.root)[1], [])
        self.assertEqual(self.read("AGENTS.md"), "# Ours\n")
        self.assertTrue((self.root / "CLAUDE.md").is_symlink())

    def test_versions_with_earlier_names_in_a_linked_folder_stop_the_install(self):
        shared = self.root.parent / "shared/tag-release"
        shared.mkdir(parents=True)
        (shared / "grok.md").write_text("x")
        (self.root / ".agents/skill-sources").mkdir(parents=True)
        (self.root / ".agents/skill-sources/tag-release").symlink_to(shared)
        with self.assertRaisesRegex(SystemExit, "grok.md to stepwise.md"):
            self.install({"grok": ["stepwise"]})
        self.assertEqual([p.name for p in shared.iterdir()], ["grok.md"])
        self.assertFalse((self.root / "AGENTS.md").exists())

    def test_two_hosts_that_share_one_real_folder_get_a_router(self):
        (self.root / ".agents/skills").mkdir(parents=True)
        (self.root / ".claude").mkdir()
        (self.root / ".claude/skills").symlink_to("../.agents/skills")
        self.install({"claude-code": ["claude-haiku"], "codex": ["gpt-astra"]})
        test_tools.fill(self.root)
        self.assertEqual(self.errors(), [])
        router = self.read(".claude/skills/write-agent-docs/SKILL.md")
        self.assertIn("versions/stepwise.md", router)
        self.assertIn("versions/outcome.md", router)
        install.uninstall(self.root)
        self.assertTrue((self.root / ".claude/skills").is_symlink())
        self.assertFalse((self.root / ".agents/agent-docs.json").exists())

    def test_linking_the_folders_after_an_install_deletes_nothing(self):
        hosts = {"claude-code": ["claude-opus"], "codex": ["gpt-astra"]}
        self.install(hosts)
        shutil.rmtree(self.root / ".claude/skills")
        (self.root / ".claude/skills").symlink_to("../.agents/skills")
        self.install(hosts)
        test_tools.fill(self.root)
        self.assertEqual(self.errors(), [])

    def test_one_linked_skill_blocks_only_itself(self):
        self.install({"claude-code": ["claude-opus"], "codex": ["gpt-astra"]})
        link = self.root / ".claude/skills/tag-release"
        link.symlink_to("../../.agents/skills/tag-release")
        test_tools.InstallTest.own_skill(self)
        _, problems = sync.sync(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn(".claude/skills/tag-release is a link", problems[0])
        self.assertTrue((self.root / ".agents/skills/tag-release/SKILL.md").is_file())
        link.unlink()
        self.assertEqual(sync.sync(self.root)[1], [])
        self.assertFalse(link.is_symlink())
        shutil.rmtree(link)
        away = self.root.parent / "team"
        away.mkdir()
        link.symlink_to(away)
        self.assertIn("out of this project", sync.sync(self.root)[1][0])
        self.assertEqual(list(away.iterdir()), [])

    def test_folder_outside_the_project_is_not_written(self):
        away = self.root.parent / "shared"
        away.mkdir()
        (self.root / ".claude").mkdir()
        (self.root / ".claude/skills").symlink_to(away)
        _, _, problems = install.install(self.root, {"claude-code": ["claude-opus"], "codex": ["gpt-astra"]})
        self.assertIn("out of this project", problems[0])
        self.assertEqual(list(away.iterdir()), [])
        self.assertTrue((self.root / ".agents/skills/write-agent-docs/SKILL.md").is_file())

    def test_claude_file_that_links_to_another_doc(self):
        (self.root / "docs").mkdir()
        (self.root / "docs/claude.md").write_text("Claude rules.\n")
        (self.root / "CLAUDE.md").symlink_to("docs/claude.md")
        self.install({"claude-code": ["claude-opus"]})
        self.assertTrue((self.root / "CLAUDE.md").is_symlink())
        self.assertIn("@AGENTS.md", self.read("docs/claude.md"))
        self.assertIn("Claude rules.", self.read("docs/claude.md"))


class Manifest(test_tools.Project):
    def change(self, edit):
        path = self.root / ".agents/agent-docs.json"
        config = json.loads(path.read_text())
        edit(config)
        path.write_text(json.dumps(config))

    def test_names_that_no_longer_exist(self):
        self.install({"codex": ["gpt-astra"]})
        self.change(lambda c: c["hosts"].update({"codex": ["gpt-old", "gpt-astra"], "oldhost": ["gpt-astra"]}))
        _, _, problems = install.install(self.root, {"codex": ["gpt-astra"]})
        self.assertEqual(len(problems), 2)
        self.assertEqual(json.loads(self.read(".agents/agent-docs.json"))["hosts"], {"codex": ["gpt-astra"]})

    def test_damaged_manifest_is_named_and_kept(self):
        self.install({"codex": ["gpt-astra"]})
        path = self.root / ".agents/agent-docs.json"
        path.write_text("<<<<<<< HEAD\n" + path.read_text())
        found = install.plan({"path": str(self.root), "kind": "repo", "models": []})
        self.assertIn("is damaged", found["damaged"])
        self.assertIn("is damaged", self.errors()[0])
        with self.assertRaises(SystemExit):
            install.install(self.root, {"codex": ["gpt-astra"]})
        self.assertTrue(path.read_text().startswith("<<<<<<<"))

    def test_missing_notes_are_reported_for_every_host(self):
        self.install({"grok": ["stepwise"], "kimi": ["scripted"]})
        test_tools.fill(self.root)
        (self.root / ".agents/models/scripted.md").unlink()
        self.assertTrue(any(".agents/models/scripted.md: missing" in e for e in self.errors()))

    def test_user_install_can_be_checked(self):
        self.install({"codex": ["gpt-astra"]}, user=True)
        self.assertEqual(self.errors(), [])
        run = subprocess.run([sys.executable, str(self.root / ".agents/tools/notes.py"), "--model", "gpt-6.3-astra"],
                             capture_output=True, text=True)
        self.assertIn("only --name and --pick work", run.stderr)


class Wording(test_tools.Project):
    def warnings(self, core):
        (self.root / "AGENTS.md").write_text(core)
        sync.sync(self.root)
        return check.check_project(self.root).warnings

    def test_no_warning_about_the_installed_files(self):
        self.install({host: list(registry.VARIANTS) for host in sync.HOSTS})
        test_tools.fill(self.root)
        found = self.warnings("# App\n\n## Commands\n\n- Full check: `make test`. Passes when it ends with `OK`.\n\n## Done\n\n- The full check passes.\n")
        self.assertEqual(found, [])

    def test_empty_sections_persona_and_repeats(self):
        self.install({"claude-code": ["claude-opus"]})
        test_tools.fill(self.root)
        line = "- Ask before running `make deploy`, because it changes what customers see."
        (self.root / "CLAUDE.md").write_text(self.read("CLAUDE.md") + line + "\n")
        found = self.warnings(f"# App\n\nYou are a senior engineer.\n\n## Ask first\n\n{line}\n\n## Rules\n\n## Commands\n\n## Done\n\n- Tests pass.\n")
        for text in ("'Rules' is empty", "persona", "1 line(s) say what AGENTS.md says"):
            with self.subTest(text):
                self.assertTrue(any(text in w for w in found), found)
        self.assertTrue(any("'## Commands' is empty" in e for e in self.errors()))

    def test_old_lines_left_in_the_claude_file(self):
        self.install({"claude-code": ["claude-haiku"]})
        test_tools.fill(self.root)
        core, claude = self.read("AGENTS.md"), self.read("CLAUDE.md")
        (self.root / "AGENTS.md").write_text(core.replace("## Commands", "## Rules\n\n- Amounts are integer cents, never floats, because a float loses one.\n\n## Commands", 1))
        found = lambda: [w for w in check.check_project(self.root).warnings if w.startswith("CLAUDE.md")]
        (self.root / "CLAUDE.md").write_text(claude + "\n- Use plan mode for changes in more than three files.\n")
        self.assertEqual(found(), [])
        (self.root / "CLAUDE.md").write_text(claude + "\nYou are a senior engineer.\n\n- IMPORTANT: amounts are integer cents, NEVER floats.\n")
        self.assertEqual(len(found()), 3)
        self.assertTrue(any("1 line(s) say what AGENTS.md says" in w for w in found()))

    def test_number_of_rules(self):
        core = "# App\n\n## Rules\n\n" + "- rule\n" * 18 + "\n## Commands\n\n- `make`\n\n## Done\n\n- Done.\n"
        self.install({"codex": ["gpt-astra"]})
        self.assertTrue(any("18 rules; the target is 15" in w for w in self.warnings(core)))
        self.assertFalse(any("rules; the target" in w for w in self.warnings(core.replace("- rule\n" * 18, "- rule\n" * 15))))

    def test_claude_file_without_claude_among_the_hosts(self):
        (self.root / "CLAUDE.md").write_text("- Use plan mode.\n")
        self.install({"codex": ["gpt-astra"]})
        test_tools.fill(self.root)
        self.assertTrue(any(w.startswith("CLAUDE.md: does not import") for w in check.check_project(self.root).warnings))
        self.assertEqual(self.read("CLAUDE.md"), "- Use plan mode.\n")

    def test_notes_that_no_model_is_sent_to(self):
        self.install({"codex": ["gpt-astra"]})
        test_tools.fill(self.root)
        (self.root / ".agents/models/grok.md").write_text("# Notes\n")
        self.assertTrue(any("grok.md: no model is sent here" in w for w in check.check_project(self.root).warnings))

    def test_ignored_files(self):
        (self.root / ".gitignore").write_text(".claude/\n")
        self.install({"claude-code": ["claude-opus"]})
        test_tools.fill(self.root)
        self.assertTrue(any(w.startswith(".claude/skills: ignored by git") for w in check.check_project(self.root).warnings))
        (self.root / ".gitignore").write_text("models/\ntools/\n")
        self.assertTrue(any(w.startswith(".agents/models, .agents/tools: ignored by git") for w in check.check_project(self.root).warnings))

    def ignored(self):
        return [w for w in check.check_project(self.root).warnings if "ignored by git" in w or "could not say" in w]

    def test_only_files_that_the_format_needs_count_as_ignored(self):
        self.install({"codex": ["gpt-astra"]})
        (self.root / ".gitignore").write_text("node_modules/\n.DS_Store\n*.log\n")
        for name in (".agents/.DS_Store", ".agents/skills/pdf-tools/node_modules/x/y.js", ".agents/skills/pdf-tools/SKILL.md"):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_text("x")
        self.assertEqual(self.ignored(), [])
        script = self.root / ".agents/skill-sources/write-agent-docs/scripts/run.log"
        script.parent.mkdir()
        script.write_text("x")
        self.assertEqual(len(self.ignored()), 1)
        self.assertTrue(self.ignored()[0].startswith(".agents/skill-sources/write-agent-docs/scripts/run.log: "))

    def test_many_files_and_a_submodule_do_not_stop_the_check(self):
        (self.root / ".gitignore").write_text(".claude/\n")
        self.install({"claude-code": ["claude-opus"]})
        many = self.root / ".agents/skill-sources/write-agent-docs/references"
        many.mkdir()
        for number in range(6000):
            (many / f"{'long-name-' * 18}{number}.md").touch()
        lib = stores.repo(self.root.parent / "lib")
        (lib / "SKILL.md").write_text("x")
        git(lib, "add", "-A")
        git(lib, "commit", "-qm", "lib")
        git(self.root, "-c", "protocol.file.allow=always", "submodule", "add", "-q", str(lib), ".agents/skill-sources/lib")
        self.assertTrue(self.ignored()[0].startswith(".claude/skills: ignored by git"))

    def test_braces_of_template_languages_are_not_slots(self):
        self.install({"codex": ["gpt-astra"]})
        test_tools.fill(self.root)
        text = self.read("AGENTS.md")
        rules = "- Quote values: `{{ .Values.name | quote }}`, `{{.Name}}`, `{{ name }}`, `${{ secrets.KEY }}`.\n"
        (self.root / "AGENTS.md").write_text(text.replace("## Commands", f"## Rules\n\n{rules}\n## Commands", 1))
        self.assertEqual(self.errors(), [])
        (self.root / "AGENTS.md").write_text(text.replace("## Commands", "## Rules\n\n- {{rule}}\n\n## Commands", 1))
        self.assertTrue(any("unfilled slot {{rule}}" in e for e in self.errors()))

    def test_nested_doc_that_links_nowhere(self):
        self.install({"codex": ["gpt-astra"]})
        (self.root / "pkg").mkdir()
        (self.root / "pkg/AGENTS.md").symlink_to("CLAUDE.md")
        self.assertIn("pkg/AGENTS.md: is a link to a missing file", self.errors())

    def test_name_of_a_converted_skill_is_no_error(self):
        report = check.Report()
        check.check_skill_text(report, "x", "release_notes", '---\nname: release_notes\ndescription: "Write the notes."\n---\n\nDo it.\n', False)
        self.assertEqual(report.errors, [])
        self.assertTrue(any("lowercase words" in w for w in report.warnings))

    def test_frontmatter(self):
        self.install({"codex": ["gpt-astra", "gpt-luna"]})
        test_tools.fill(self.root)
        source = self.root / ".agents/skill-sources/tag-release"
        source.mkdir()

        def versions(head, other=None):
            for name, text in (("outcome", head), ("stepwise", other or head)):
                (source / f"{name}.md").write_text(f"---\nname: tag-release\n{text}\n---\n\nRun it.\n")
            sync.sync(self.root)
            return self.read(".agents/skills/tag-release/SKILL.md"), check.check_project(self.root)

        router, report = versions('description: "Tag it. Use when the user says \\"ship it\\""\ndisable-model-invocation: true')
        self.assertIn('description: "Tag it. Use when the user says \\"ship it\\""\ndisable-model-invocation: true\n---', router)
        self.assertEqual(report.errors, [])
        self.assertTrue(any("does not name the skill `tag-release`" in w for w in report.warnings))
        _, report = versions('description: "Tag it."\ndisable-model-invocation: true', 'description: "Tag it."')
        self.assertTrue(any("differ in frontmatter" in e for e in report.errors))
        _, report = versions("description: >-\n  Tag it.")
        self.assertTrue(any("on one line in quotes" in e for e in report.errors))
        _, report = versions('description: "Tag it."\nmodel: opus')
        self.assertTrue(any("if one is a limit" in e for e in report.errors))
        _, report = versions('description: "Tag it."\n---\n\n## Steps\n\n## Files\n\nRead `references/none.md`.\n\n---')
        self.assertTrue(any("names a missing file: references/none.md" in e for e in report.errors))
        self.assertTrue(any("'Steps' is empty" in w for w in report.warnings))


class CommandLine(test_tools.CommandLineTest):
    def sessions(self, *models):
        """Claude Code sessions of these models in the project."""
        for number, model in enumerate(models):
            stores.write(self.root.parent / f".claude/projects/app/c{number}.jsonl", [stores.claude_line(model, self.root)])

    def test_a_host_named_by_hand_leaves_the_others(self):
        self.sessions("claude-opus-5-6")
        (self.root.parent / ".local/share/opencode").mkdir(parents=True)
        self.assertIn("add --variant opencode=VARIANT to install", self.run_tool("plan")[1])
        self.assertEqual(self.run_tool("install", "--variant", "opencode=scripted")[0], 0)
        self.assertEqual(json.loads(self.read(".agents/agent-docs.json"))["hosts"], {"claude-code": ["claude-opus"], "opencode": ["scripted"]})
        tool = self.root / ".agents/tools/notes.py"
        self.assertEqual(self.run_tool("--name", "--model", "mistral-small", script=tool)[1], "scripted\n")     # no pattern knows it, but the host says enough

    def test_a_model_placed_by_hand_stays_there(self):
        self.sessions("claude-opus-5-6", "my-coder")
        self.assertIn("add --place my-coder=scripted to install", self.run_tool("plan")[1])
        self.assertNotEqual(self.run_tool("install", "--place", "my-coder")[0], 0)
        self.assertEqual(self.run_tool("install", "--place", "Ollama/My-Coder=scripted")[0], 0)
        for _ in range(2):
            config = json.loads(self.read(".agents/agent-docs.json"))
            self.assertEqual((sorted(config["hosts"]["claude-code"]), config["placed"]), (["claude-opus", "scripted"], {"my-coder": "scripted"}))
            self.assertEqual(self.run_tool("--name", "--model", "my-coder", script=self.root / ".agents/tools/notes.py")[1], "scripted\n")
            self.assertEqual(self.run_tool("install")[0], 0)        # a refresh keeps it
        self.assertNotIn("placed by name only", self.run_tool("plan")[1])

    def test_tools_without_a_manifest_stop_the_install(self):
        self.install({"codex": ["gpt-astra"]})
        (self.root / ".agents/agent-docs.json").unlink()
        code, _, err = self.run_tool("install", "--variant", "codex=gpt-astra")
        self.assertEqual((code != 0, "Restore that file from git" in err), (True, True), err)

    """Only the cases below; the inherited ones run in test_tools."""

    def test_scope(self):
        self.assertEqual(self.run_tool("install", "--variant", "codex=gpt-astra")[0], 0)
        (self.root / "pkg").mkdir()
        for command in ("check", "plan"):
            self.assertIn(str(self.root), self.run_tool(command, "--project", str(self.root / "pkg"))[1])
        for command in ("check", "uninstall", "install"):
            code, _, err = self.run_tool(command, "--all")
            self.assertEqual(code, 1)
            self.assertIn("named projects", err)
        for command in ("plan", "install"):
            code, out, err = self.run_tool(command, "--project", str(self.root / "nothing"))
            self.assertEqual(code, 1)
            self.assertIn("does not exist", out + err)
        self.assertIn("No git repository was used", self.run_tool("plan", "--all")[1])
        for command in ("plan", "install"):
            self.assertIn("only a folder inside the repository", self.run_tool(command, "--project", str(self.root / "pkg"))[1])
            for same in (self.root, self.root.parent / "linked", self.root.parent / self.root.name.upper()):
                if same.name == "linked" and not same.exists():
                    same.symlink_to(self.root)
                if same.exists():       # the last one only where upper and lower case are the same folder
                    self.assertNotIn("only a folder inside", self.run_tool(command, "--project", str(same))[1])

    def test_installed_project_without_sessions_keeps_its_choice(self):
        stores.build(self.root.parent, stores.repo(self.root.parent / "busy"), stores.repo(self.root.parent / "other"))
        self.install({"codex": ["gpt-luna"]})
        out = self.run_tool("plan")[1]
        self.assertIn("  codex: gpt-luna\n  this is the earlier choice", out)
        self.assertNotIn("no sessions here", out)
        self.assertNotIn("--variant claude-code", self.run_tool("install")[1])
        self.assertEqual(json.loads(self.read(".agents/agent-docs.json"))["hosts"], {"codex": ["gpt-luna"]})

    def test_check_goes_on_after_a_nested_doc_that_is_not_utf8(self):
        self.install({"codex": ["gpt-luna"]})
        (self.root / "pkg").mkdir()
        (self.root / "pkg/AGENTS.md").write_bytes("Größe\n".encode("latin-1"))
        self.assertIn("error(s)", self.run_tool("check")[1])

    def test_one_refused_project_stops_all_of_them(self):
        good, bad = stores.repo(self.root.parent / "good"), stores.repo(self.root.parent / "bad")
        (bad / "CLAUDE.md").write_text("# Bad\n")
        (bad / "AGENTS.md").symlink_to("CLAUDE.md")
        code, _, err = self.run_tool("install", "--project", str(good), "--project", str(bad), "--variant", "codex=gpt-astra")
        self.assertEqual(code, 1)
        self.assertIn("nothing was installed", err)
        self.assertFalse((good / ".agents").exists())

    def test_project_without_sessions_is_offered_the_main_models(self):
        stores.build(self.root.parent, stores.repo(self.root.parent / "busy"), stores.repo(self.root.parent / "other"))
        out = self.run_tool("plan")[1]
        self.assertIn("--variant claude-code=claude-opus", out)
        self.assertIn("--variant codex=gpt-astra", out)

    def test_model_without_notes_uses_its_hosts_notes(self):
        self.install({"claude-code": ["claude-opus", "claude-haiku"], "kimi": ["outcome", "scripted"]})
        tool, env = self.root / ".agents/tools/notes.py", {"CLAUDE_CODE_SESSION_ID": "unknown"}
        self.assertEqual(self.run_tool("--name", "--model", "claude-sonnet-5-6", script=tool, env=env)[1], "outcome\n")
        for event in ('{"model":"claude-sonnet-5-6"}', '["x"]', '{"model": 5}', "no json"):
            self.assertEqual(self.run_tool("--hook", script=tool, stdin=event)[:2], (0, ""))


for _name in [n for n in dir(test_tools.CommandLineTest) if n.startswith("test_") and n not in vars(CommandLine)]:
    setattr(CommandLine, _name, None)


class OddStores(unittest.TestCase):
    setUp = test_scan.ScanTest.setUp
    rows = test_scan.ScanTest.rows

    def test_one_damaged_record_hides_nothing_else(self):
        claude = self.home / ".claude/projects/app"
        (claude / "gone.jsonl").symlink_to("nowhere.jsonl")
        with (claude / "c1.jsonl").open("a") as log:
            log.write('{"type":"assistant","message":"hi"}\n')
        db = sqlite3.connect(self.home / ".codex/state_5.sqlite")
        db.execute("insert into threads values ('t9', null, 5, ?, 'cli', 'user', '', null, 3)", (int(stores.NOW),))
        db.commit()
        db.close()
        (self.home / ".grok/sessions/app/g2").mkdir()
        (self.home / ".grok/sessions/app/g2/summary.json").write_text(json.dumps({"info": "x", "last_active_at": stores.iso()}))
        report = scan.scan()
        self.assertEqual({e["status"] for e in report["hosts"].values()}, {"ok"})
        self.assertIn(("claude-code", "claude-opus-5-6"), self.rows(report, self.app))
        self.assertIn(("grok", "grok-4.7"), self.rows(report, self.app))
        for host in ("claude-code", "grok"):
            self.assertIn("1 records could not be read", report["hosts"][host]["note"])

    def test_error_notes_hold_no_stored_text(self):
        db = sqlite3.connect(self.home / ".kent/db/main.sqlite3")
        db.execute("update sessions set locked_json = cast(? as text) where id = 'e1'",
                   (b'{"model":"gpt-6.3-astra","key":"' + stores.SECRET.encode() + b' \xe9"}',))
        db.commit()
        db.close()
        (self.home / ".hermes/state.db").write_bytes(b"SQLite format 3\0" + stores.SECRET.encode() * 200)
        report = json.dumps(scan.scan())
        self.assertNotIn(stores.SECRET, report)
        self.assertIn("could not be read", report)

    def test_reading_changes_nothing_in_the_stores(self):
        for store in (self.home / ".hermes/state.db", self.home / ".codex/state_5.sqlite"):
            db = sqlite3.connect(store)
            db.execute("pragma journal_mode=wal")
            db.close()

        def listing():
            return {p.relative_to(self.home).as_posix(): (p.read_bytes(), p.stat().st_mtime_ns)
                    for p in self.home.rglob("*") if p.is_file()}
        before = listing()
        self.assertEqual(scan.scan()["hosts"]["hermes"]["status"], "ok")
        self.assertEqual(listing(), before)

    def test_newest_rows_of_a_live_store_are_seen(self):
        db = sqlite3.connect(self.home / ".hermes/state.db")
        self.addCleanup(db.close)
        db.execute("pragma journal_mode=wal")
        db.execute("insert into sessions values ('h9', 'grok-4.7', ?, null, ?, ?, null)", (str(self.app), stores.NOW, stores.NOW))
        db.commit()
        self.assertIn(("hermes", "grok-4.7"), self.rows(scan.scan(), self.app))

    def test_folder_that_may_not_be_entered(self):
        locked = self.home / "locked"
        (locked / "inner").mkdir(parents=True)
        locked.chmod(0o000)
        self.addCleanup(locked.chmod, 0o755)
        stores.write(self.home / ".claude/projects/x/c8.jsonl", [stores.claude_line("claude-opus-5-6", locked / "inner")])
        self.assertIn(("claude-code", "claude-opus-5-6"), self.rows(scan.scan(), self.app))

    def test_folders_of_another_system_are_not_this_project(self):
        stores.write(self.home / ".claude/projects/x/c9.jsonl", [stores.claude_line("claude-fable-5-2", "C:\\Users\\x\\shop")])
        here = os.getcwd()
        os.chdir(self.app)
        self.addCleanup(os.chdir, here)
        self.assertNotIn(("claude-code", "claude-fable-5-2"), self.rows(scan.scan(), self.app))

    def test_bare_repositories(self):
        seed = stores.repo(self.home / "code/seed")
        git(seed, "symbolic-ref", "HEAD", "refs/heads/main")
        git(seed, "commit", "-q", "--allow-empty", "-m", "start")
        box = self.home / "code/box"
        box.mkdir()
        subprocess.run(["git", "clone", "-q", "--bare", str(seed), str(box / ".git")], check=True, capture_output=True)
        projects = scan.Projects()
        self.assertEqual(projects.resolve(str(box))[1], "folder")
        self.assertTrue(scan.git_folder(box / ".git"))
        git(box, "worktree", "add", "-q", str(box / "main"))
        git(box, "worktree", "add", "-q", str(box / "feature"))
        projects = scan.Projects()
        self.assertEqual(projects.resolve(str(box / "feature")), (str(box / "main"), "repo"))
        self.assertEqual(projects.resolve(str(box)), (str(box / "main"), "repo"))
        self.assertFalse(scan.git_folder(box / "feature"))

    def test_deleted_worktree_is_found_by_the_remote_alone(self):
        for path in (self.home / ".claude", self.home / ".kimi-code", self.home / ".cursor", self.home / "Library", self.home / ".hermes"):
            shutil.rmtree(path)
        self.assertEqual(self.rows(scan.scan(only=[str(self.other)]), self.other), {("codex", "gpt-6.3-astra"): (1, 0)})

    def test_remote_spellings(self):
        for url in ("git@example.com:team/app.git", "https://example.com/team/app", "https://u@example.com/team/app/",
                    "ssh://git@example.com:22/team/app.git/", "ssh://git@example.com/team/app.git"):
            self.assertEqual(scan._origin_key(url), "example.com/team/app", url)

    def test_own_tmp_folder_is_a_place_for_projects(self):
        with mock.patch.object(scan, "TEMP_ROOTS", ("/tmp/", "/private/tmp/")):
            self.assertFalse(scan._temporary(Path("/home/NAME/code/tmp/tool")))
            self.assertTrue(scan._temporary(Path("/tmp/tool")))


class LinesOfTheOldDocs(test_tools.Project):
    """The rollout check names what was in the committed docs and is in none now."""

    def lost(self, old, new, name="CLAUDE.md"):
        (self.root / name).write_text(old, encoding="utf-8")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", "docs", "--allow-empty")
        self.install({"codex": ["gpt-astra"]})
        (self.root / name).unlink()
        (self.root / "AGENTS.md").write_text(new, encoding="utf-8")
        sync.sync(self.root)
        return install.lost_lines(self.root)

    def test_moved_and_reworded_rules_are_found(self):
        self.assertEqual(self.lost("# App\n\n- IMPORTANT: amounts are integer cents, NEVER floats.\n- Ask before `make close-month`.\n",
                                   "# App\n\n## Rules\n\n- Keep each amount as an integer number of cents, because a float loses one.\n"
                                   "- Ask before running `make close-month`.\n"), [])

    def test_a_dropped_rule_is_named(self):
        self.assertEqual(self.lost("- Amounts are integer cents, never floats.\n- Ask before `make close-month`.\n", "- Ask before `make close-month`.\n"),
                         ["CLAUDE.md: - Amounts are integer cents, never floats."])

    def test_a_dropped_command_is_named(self):
        old = "- Never edit src/schema.py by hand; run `make schema`.\n"
        self.assertEqual(self.lost(old, "- Do not edit `src/schema.py` by hand; it is a generated schema.\n"), ["CLAUDE.md: " + old.strip()])

    def test_code_spans_are_paired(self):
        self.assertEqual(self.lost("- Run `make` before you open `docs/style.md`.\n", "- Before you open `docs/style.md`, run `make`.\n"), [])

    def test_command_after_a_short_code_span(self):
        self.assertEqual(self.lost("- After editing `schema.sql`, run `npm run schema`.\n", "- After editing `schema.sql`, make the schema again.\n"),
                         ["CLAUDE.md: - After editing `schema.sql`, run `npm run schema`."])

    def test_commands_in_a_code_block(self):
        old = "```bash\nnpm run build\n$ npm run lint\nnpm run db:generate   # after a schema change\n# only a comment\n```\n\n```\nsrc/\n├── api/\n```\n"
        self.assertEqual(self.lost(old, "- Build: `npm run build`\n- The code is in `src/`. The schema change needs a client.\n"),
                         ["CLAUDE.md: $ npm run lint", "CLAUDE.md: npm run db:generate   # after a schema change"])

    def test_fences_of_every_form(self):
        old = "```npm run a```\n\n- Ask the owner before a release.\n\n````md\n```\nnpm run b\n```\n````\n\n```bash\nnpm run deploy \\\n  --all\n```\n"
        new = "- `npm run a`\n- Before a release, ask the owner.\n- `npm run b`\n"
        found = self.lost(old, new)
        self.assertEqual([f for f in found if "npm" in f or "owner" in f], ["CLAUDE.md: npm run deploy --all"])

    def test_continued_command_on_one_line(self):
        self.assertEqual(self.lost("```bash\nnpm run deploy \\\n  --all\n```\n", "- Deploy: `npm run deploy --all`\n"), [])

    def test_unchanged_docs_with_windows_line_ends(self):
        for name in ("AGENTS.md", "CLAUDE.md"):
            (self.root / name).write_bytes(b"# App\r\n\r\n- Ask before a release.\r\n")
        self.install({"claude-code": ["claude-opus"], "codex": ["gpt-astra"]})
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", "docs")
        self.assertEqual(install.lost_lines(self.root), [])

    def test_doc_behind_a_link_into_a_submodule(self):
        shared = stores.repo(self.root.parent / "shared")
        (shared / "CLAUDE.md").write_text("- Amounts are integer cents, never floats.\n")
        git(shared, "add", "-A")
        git(shared, "commit", "-qm", "docs")
        git(self.root, "-c", "protocol.file.allow=always", "submodule", "add", "-q", str(shared), "docs")
        (self.root / "CLAUDE.md").symlink_to("docs/CLAUDE.md")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", "docs")
        self.assertEqual(install.save_copies(self.root), "")
        (self.root / "docs/CLAUDE.md").write_text("- Ask before a release.\n")
        folder = install.save_copies(self.root)
        self.addCleanup(shutil.rmtree, folder)
        self.assertTrue((Path(folder) / "CLAUDE.md").is_file())
        self.assertEqual(install.lost_lines(self.root), ["CLAUDE.md: - Amounts are integer cents, never floats."])

    def test_words_that_only_occur_far_apart(self):
        new = ("- Write each status with the event helper.\n\n## A\n\ntext\n\n## B\n\n- The parcel table is large.\n\n## C\n\ntext\n\n"
               "- Change nothing without a migration.\n")
        self.assertEqual(self.lost("- Change the parcel status only through the event helper of the table.\n", new),
                         ["CLAUDE.md: - Change the parcel status only through the event helper of the table."])

    def test_short_rules_and_text_without_spaces(self):
        self.assertEqual(self.lost("- Use pnpm.\n- 金额用整数分保存。\n- 发布前先询问。\n@docs/style.md\n@AGENTS.md\n", "- 发布之前先询问用户。\n"),
                         ["CLAUDE.md: - Use pnpm.", "CLAUDE.md: - 金额用整数分保存。", "CLAUDE.md: @docs/style.md"])

    def test_old_doc_behind_a_link(self):
        (self.root / "docs").mkdir()
        (self.root / "docs/agents.md").write_text("- Amounts are integer cents, never floats.\n")
        (self.root / "AGENTS.md").symlink_to("docs/agents.md")
        (self.root / "CLAUDE.md").symlink_to("AGENTS.md")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", "docs")
        (self.root / "docs/agents.md").write_text("- Ask before a release.\n")
        self.assertEqual(install.lost_lines(self.root), ["AGENTS.md: - Amounts are integer cents, never floats."])

    def test_other_languages(self):
        self.assertEqual(self.lost("- Суммы хранятся в целых копейках.\n- Перед выкладкой спросить.\n", "- Перед выкладкой надо спросить.\n"),
                         ["CLAUDE.md: - Суммы хранятся в целых копейках."])

    def test_without_a_commit_or_an_old_doc(self):
        self.install({"codex": ["gpt-astra"]})
        self.assertEqual(install.lost_lines(self.root), [])

    def test_an_empty_old_doc(self):
        self.assertEqual(self.lost("", "- Ask before `make close-month`.\n"), [])


class SkillsOfOtherHosts(test_tools.Project):
    """A skill in the folder of a host that is not installed must stay there."""
    OLD = ".claude/skills/tag-release/SKILL.md"

    def setUp(self):
        super().setUp()
        path = self.root / self.OLD
        path.parent.mkdir(parents=True)
        path.write_text("---\nname: tag-release\ndescription: Tag a release.\n---\n\nRun `make tag`.\n")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-qm", "start")

    def lost(self):
        return [e for e in self.errors() if "nothing writes the skill there again" in e]

    def convert(self):
        source = self.root / ".agents/skill-sources/tag-release"
        source.mkdir(parents=True)

    def test_plan_marks_the_folder(self):
        def own(*hosts):
            rows = [{"host": h, "model": m, "sessions": 2, "subagent_sessions": 0, "last_used": "2026-12-26"} for h, m in hosts]
            return install.plan({"path": str(self.root), "kind": "repo", "models": rows})["own_skills"]
        self.assertEqual(own(("claude-code", "claude-opus-5-6")), [".claude/skills/tag-release"])
        self.assertEqual(own(), [".claude/skills/tag-release"])
        self.assertIn("(convert it, but this folder stays: ", own(("codex", "gpt-6.3-astra"))[0])
        self.install({"claude-code": ["claude-opus"]})
        self.assertEqual([s for s in own(("codex", "gpt-6.3-astra")) if "tag-release" in s], [".claude/skills/tag-release"])

    def test_link_of_a_host_that_is_not_installed_stays(self):
        real = self.root / ".agents/skills/tag-release"
        real.parent.mkdir(parents=True)
        shutil.move(str((self.root / self.OLD).parent), str(real))
        (self.root / self.OLD).parent.symlink_to("../../.agents/skills/tag-release")
        rows = [{"host": "codex", "model": "gpt-6-luna", "sessions": 2, "subagent_sessions": 0, "last_used": "2026-12-26"}]
        self.assertEqual(install.plan({"path": str(self.root), "kind": "repo", "models": rows})["own_skills"], [
            ".agents/skills/tag-release",
            ".claude/skills/tag-release (link to .agents/skills/tag-release) (this link stays: its host is not installed here)"])

    def test_kept_link_that_leads_nowhere_is_named(self):
        old = self.root / ".codex/skills/tag-release"
        old.parent.mkdir(parents=True)
        shutil.move(str((self.root / self.OLD).parent), str(old))
        link = (self.root / self.OLD).parent
        link.symlink_to("../../.codex/skills/tag-release")
        self.install({"codex": ["gpt-luna"]})
        self.convert()
        (self.root / ".agents/skill-sources/tag-release/stepwise.md").write_text('---\nname: tag-release\ndescription: "Tag a release."\n---\n\nRun `make tag`.\n')
        shutil.rmtree(old)
        sync.sync(self.root)
        found = [e for e in self.errors() if "leads nowhere" in e]
        self.assertEqual(len(found), 1)
        command = found[0].split("`")[1]
        self.assertEqual(command, "ln -sfn ../../.agents/skills/tag-release .claude/skills/tag-release")
        subprocess.run(command.split(), cwd=self.root, check=True)
        self.assertTrue((link / "SKILL.md").is_file())
        self.assertEqual([e for e in self.errors() if "leads nowhere" in e], [])

    def test_rollout_check_names_a_skill_without_versions(self):
        self.assertEqual(install.unconverted(self.root), [])            # nothing is installed yet
        self.install({"codex": ["gpt-astra"]})
        self.assertEqual(install.unconverted(self.root), [".claude/skills/tag-release"])
        self.convert()
        self.assertEqual(install.unconverted(self.root), [])

    def test_check_reports_a_lost_skill(self):
        self.install({"codex": ["gpt-astra"]})
        self.convert()
        self.assertEqual(self.lost(), [])
        shutil.rmtree((self.root / self.OLD).parent)
        self.assertEqual(len(self.lost()), 1)
        git(self.root, "add", "-A")                 # the same when the deletion is staged
        self.assertEqual(len(self.lost()), 1)
        self.install({"claude-code": ["claude-opus"]})
        self.assertEqual(self.lost(), [])


if __name__ == "__main__":
    unittest.main()
