#!/usr/bin/env python3
"""Check this repository: registry, variants, skill versions, links, sources, privacy."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check  # noqa: E402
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


def check_registry(report):
    for name, entry in registry.VARIANTS.items():
        if entry["level"] not in ("frontier", "standard", "light", "local"):
            report.error("registry", f"{name}: unknown level {entry['level']}")
        for row in entry["models"]:
            re.compile(row["pattern"])
            if row["fit"] == "shared" and not row.get("why"):
                report.error("registry", f"{name}: shared pattern {row['pattern']} has no reason")
        for part in ("guide.md", "model-notes.md", "SKILL.md"):
            if not (REPO / "variants" / name / part).is_file():
                report.error(f"variants/{name}", f"no {part}")
        for page in ("README.md", "docs/variants.md"):
            if f"variants/{name}/" not in (REPO / page).read_text():
                report.error(page, f"does not link to variants/{name}/")
    for path in (REPO / "variants").iterdir():
        if path.is_dir() and path.name not in registry.VARIANTS:
            report.error(f"variants/{path.name}", "not in the registry")


def check_skill_versions(report):
    for folder in sorted(p for p in (REPO / "skills").iterdir() if p.is_dir()):
        contract = (folder / "contract.md").read_text()
        needles = re.findall(r"^- contains: `(.+)`$", contract, re.M)
        for variant, entry in registry.VARIANTS.items():
            path, where = folder / f"{variant}.md", f"skills/{folder.name}/{variant}.md"
            excused = f"No version for `{variant}`" in contract
            if path.is_file() == excused:
                report.error(where, "exists although the contract excuses it" if excused else "missing")
            if not path.is_file():
                continue
            text = path.read_text()
            check.check_skill_text(report, where, folder.name, text, entry["local"])
            for needle in needles:
                if needle not in text:
                    report.error(where, f"the contract requires the text `{needle}`")


def check_templates(report):
    for name, entry in registry.VARIANTS.items():
        for part, limit in (("model-notes.md", check.NOTES_CHARS), ("SKILL.md", check.SKILL_BYTES)):
            path = REPO / "variants" / name / part
            if path.is_file():
                text = path.read_text()
                if len(text) > limit:
                    report.error(f"variants/{name}/{part}", f"{len(text)} characters, over {limit}")
                if not text.startswith("> Template."):
                    report.error(f"variants/{name}/{part}", "does not start with the '> Template.' note")
                check.check_wording(report, f"variants/{name}/{part}", check.SLOT.sub("x", text), entry["local"])


def check_links_and_sources(report):
    evidence = (REPO / "docs/evidence.md").read_text()
    known = set(re.findall(r"^\*\*([A-Za-z]+-?\d+)\*\*", evidence, re.M))
    tried = evidence.partition("\n## Tried here\n")[2].strip()
    if len(tried) < 40:
        report.error("docs/evidence.md", "'Tried here' is empty; write what was tried with which model, or that nothing was")
    for path, name, text in texts():
        if PRIVATE.search(text) and name != "tools/validate.py":
            report.error(name, f"personal path or address: {PRIVATE.search(text).group(0)}")
        if path.suffix != ".md":
            continue
        for target in re.findall(r"\]\((?!https?:|mailto:|#)([^)\s#]+)", text):
            if not (path.parent / target).exists():
                report.error(name, f"link to a missing file: {target}")
        if name.startswith(("variants/", "docs/")) and name != "docs/evidence.md":
            for group in re.findall(r"\[((?:[A-Za-z]+-?\d+)(?:, (?:[A-Za-z]+-?\d+))*)\]", text):
                for source in group.split(", "):
                    if source not in known:
                        report.error(name, f"cites {source}, which docs/evidence.md does not have")


def check_hosts(report):
    page = (REPO / "docs/hosts.md").read_text()
    for host in sorted(set(sync.HOSTS) | set(scan.READERS)):
        if f"`{host}`" not in page:
            report.error("docs/hosts.md", f"does not describe `{host}`")


def main() -> int:
    report = check.Report()
    for part in (check_registry, check_skill_versions, check_templates, check_links_and_sources, check_hosts):
        part(report)
    return check.show(report)


if __name__ == "__main__":
    sys.exit(main())
