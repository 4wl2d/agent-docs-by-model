#!/usr/bin/env python3
"""Check this repository: registry, notes, skill versions, links, sources, privacy."""
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check  # noqa: E402
import install  # noqa: E402
import registry  # noqa: E402
import scan  # noqa: E402
import sync  # noqa: E402

REPO = registry.REPO
PRIVATE = re.compile(r"/Users/(?!NAME)\w+|/home/(?!NAME)\w+|[\w.+-]+@(?!users\.noreply|example\.)[\w-]+\.(com|me|org|net|io)\b")


def texts():
    for path in sorted(REPO.rglob("*")):
        inside = path.relative_to(REPO).parts
        if path.is_file() and inside[0] not in (".git", ".kb", ".codegraph", "reports") and "__pycache__" not in inside \
                and path.suffix in (".md", ".json", ".py", ".yml", ".template"):
            yield path, path.relative_to(REPO).as_posix(), path.read_text()


CITED = re.compile(r"\[((?:[A-Za-z]+-?\d+)(?:, (?:[A-Za-z]+-?\d+))*)\]")
COMMENT = re.compile(r"<!--.*?-->", re.S)


def check_registry(report):
    page = (REPO / "docs/grades.md").read_text()
    for name, entry in registry.VARIANTS.items():
        if entry["grade"] not in registry.GRADES:
            report.error("registry", f"{name}: unknown grade {entry['grade']}")
        for row in entry["models"]:
            re.compile(row["pattern"])
            if row["fit"] not in ("tuned", "shared", "graded", "name"):
                report.error("registry", f"{name}: unknown fit {row['fit']}")
            if row["fit"] in ("shared", "graded") and not row.get("why"):
                report.error("registry", f"{name}: pattern {row['pattern']} has no reason")
        if not (REPO / f"format/notes/{name}.md").is_file():
            report.error(f"format/notes/{name}.md", "missing")
        if f"`{name}`" not in page:
            report.error("docs/grades.md", f"does not name `{name}`")
    if list(registry.VARIANTS)[-1] != "stepwise" or registry.VARIANTS["stepwise"]["models"][-1]["pattern"] != ".":
        report.error("registry", "stepwise has to be last and to end with the pattern '.', so that every id has a place")
    for old, new in registry.FORMERLY.items():
        if new not in registry.VARIANTS or old in registry.VARIANTS:
            report.error("registry", f"formerly: {old} -> {new} leads nowhere")


def check_notes(report):
    """What install puts together for each variant, and a source for every line of it."""
    for path in sorted((REPO / "format/notes").glob("*.md")):
        if path.stem not in registry.VARIANTS:
            report.error(f"format/notes/{path.name}", "not in the registry")
        lines = path.read_text().splitlines()
        for before, line in zip(["", *lines], lines):
            if path.stem not in registry.GRADES and line and not line.startswith("<!--") and not CITED.search(before):
                report.error(f"format/notes/{path.name}", f"no comment with a source above: {line[:60]}")
    for name in registry.VARIANTS:
        where, text = f"the notes for {name}", install.notes_for(name)
        rules = check.count_rules(text, everywhere=True)
        if rules > check.NOTES_RULES or len(text) > check.NOTES_CHARS:
            report.error(where, f"{rules} list items and {len(text)} characters; the limits are {check.NOTES_RULES} and {check.NOTES_CHARS}")
        if CITED.search(text) or "<!--" in text:
            report.error(where, "a source or comment is left in the text that models read")
        check.check_wording(report, where, text, check.may_be_local(registry.VARIANTS[name]["grade"]))


def check_skill_versions(report):
    for folder in sorted(p for p in (REPO / "skills").iterdir() if p.is_dir()):
        texts = {}
        for grade in registry.GRADES:
            path, where = folder / f"{grade}.md", f"skills/{folder.name}/{grade}.md"
            if not path.is_file():
                report.error(where, "missing")
                continue
            texts[grade] = path.read_text()
            check.check_skill_text(report, where, folder.name, texts[grade], check.may_be_local(grade))
        if len({sync.field(sync.split_frontmatter(t)[0], "description") for t in texts.values()}) > 1:
            report.error(f"skills/{folder.name}", "the versions differ in their description")
        # A scripted version may do a smaller job, so only the others have to hold every command of the reference.
        check.check_versions_agree(report, f"skills/{folder.name}", {g: t for g, t in texts.items() if g != "scripted"}, "")
        for path in folder.iterdir():
            if path.stem not in registry.VARIANTS:
                report.error(f"skills/{folder.name}/{path.name}", "is no version for a grade or a model")


def check_example(report):
    """The example has to be what the format asks for."""
    source, texts = REPO / "examples/parcel-api/skill", {}
    for grade in registry.GRADES:
        texts[grade] = (source / f"{grade}.md").read_text()
        check.check_skill_text(report, f"examples/parcel-api/skill/{grade}.md", "add-carrier-adapter", texts[grade], check.may_be_local(grade))
    check.check_versions_agree(report, "examples/parcel-api/skill", texts, (source / "scripts/new_adapter.py").read_text())
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "AGENTS.md").write_text((REPO / "examples/parcel-api/AGENTS.example.md").read_text())
        found = check.Report()
        install.install(root, {"codex": ["gpt-astra", "scripted"]})
        check.check_core(found, root, sync.manifest(root))
        for text in found.errors + found.warnings:
            if "names a missing file" not in text:      # the paths exist only in the example
                report.error("examples/parcel-api/AGENTS.example.md", text)


def check_templates(report):
    for grade in registry.GRADES:
        where = f"format/skill/{grade}.md"
        text = (REPO / where).read_text()
        if not text.startswith("<!--\nTemplate."):
            report.error(where, "does not start with the comment for the author")
        body = COMMENT.sub("", text, count=1).lstrip("\n")
        check.check_wording(report, where, check.SLOT.sub("x", body), check.may_be_local(grade))
        if not body.startswith("---\nname: "):
            report.error(where, "no frontmatter after the comment")
    if not (REPO / "format/AGENTS.template.md").read_text().startswith("> Template."):
        report.error("format/AGENTS.template.md", "does not start with the '> Template.' note")


def check_links_and_sources(report):
    evidence = (REPO / "docs/evidence.md").read_text()
    known, cited = set(re.findall(r"^\*\*([A-Za-z]+-?\d+)\*\*", evidence, re.M)), set()
    tried = evidence.partition("\n## Tried here\n")[2].strip()
    if len(tried) < 40:
        report.error("docs/evidence.md", "'Tried here' is empty; write what was tried with which model, or that nothing was")
    for path, name, text in texts():
        if PRIVATE.search(text) and name != "tools/validate.py":
            report.error(name, f"personal path or address: {PRIVATE.search(text).group(0)}")
        if name != "docs/evidence.md" and name.startswith(("format/", "docs/", "registry/")):
            for group in CITED.findall(text):
                for source in group.split(", "):
                    cited.add(source)
                    if source not in known:
                        report.error(name, f"cites {source}, which docs/evidence.md does not have")
        if path.suffix != ".md":
            continue
        for target in re.findall(r"\]\((?!https?:|mailto:|#)([^)\s#]+)", text):
            if not (path.parent / target).exists():
                report.error(name, f"link to a missing file: {target}")
    if known - cited:
        report.error("docs/evidence.md", f"nothing cites {', '.join(sorted(known - cited))}; delete the entries, because nobody keeps them true")


def check_hosts(report):
    page = (REPO / "docs/hosts.md").read_text()
    for host in sorted(set(sync.HOSTS) | set(scan.READERS)):
        if f"`{host}`" not in page:
            report.error("docs/hosts.md", f"does not describe `{host}`")


def main() -> int:
    report = check.Report()
    for part in (check_registry, check_notes, check_skill_versions, check_example, check_templates, check_links_and_sources, check_hosts):
        part(report)
    return check.show(report)


if __name__ == "__main__":
    sys.exit(main())
