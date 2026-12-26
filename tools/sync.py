#!/usr/bin/env python3
"""Write everything that is generated from the sources in .agents/.

    sync.py             regenerate host skill folders, notes files and managed blocks
    sync.py --check     change nothing; exit 1 if something is out of date

Sources, edited by hand or by an agent:
    .agents/agent-docs.json                 hosts, variants and model patterns
    .agents/models/<variant>.md             model notes
    .agents/skill-sources/<skill>/<variant>.md

Generated, never edited directly:
    <host skill folder>/<skill>/            SKILL.md, plus versions/ when several models share the folder
    .grok/rules/model-notes.md, .kimi-code/AGENTS.md
    the marked blocks in AGENTS.md and CLAUDE.md

A file that was not written by this script is never overwritten.
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

BEGIN, END = "<!-- agent-docs:begin -->", "<!-- agent-docs:end -->"
# Both markers on lines of their own, with no second begin marker between them.
BLOCK = re.compile(rf"^{BEGIN}$(?:(?!{BEGIN}).)*?^{END}$", re.S | re.M)

COPIED = ("scripts", "references", "assets", "agents")    # folders next to the versions that go along with a skill

# Where each host reads project skills, and the file it loads by itself for model notes.
HOSTS = {
    "claude-code": {"skills": ".claude/skills", "notes": ""},       # through the CLAUDE.md block
    "codex": {"skills": ".agents/skills", "notes": ""},
    "cursor": {"skills": ".agents/skills", "notes": ""},
    "grok": {"skills": ".agents/skills", "notes": ".grok/rules/model-notes.md"},
    "hermes": {"skills": ".agents/skills", "notes": ""},
    "kent": {"skills": ".kent/skills", "notes": ""},
    "kimi": {"skills": ".agents/skills", "notes": ".kimi-code/AGENTS.md"},
    "opencode": {"skills": ".agents/skills", "notes": ""},
    "pi": {"skills": ".agents/skills", "notes": ""},
}

# Skill folders that a project may have had before, and the host each belongs to.
SKILL_FOLDERS = {".claude/skills": "claude-code", ".kent/skills": "kent", ".codex/skills": "codex", ".grok/skills": "grok",
                 ".cursor/skills": "cursor", ".hermes/skills": "hermes", ".kimi-code/skills": "kimi"}

AGENTS_BLOCK = """## Model notes

The rules above are the same for every model. How to work with them differs, and is written per model in `.agents/models/`.
If notes for your model are not in your context yet, run `python3 .agents/tools/notes.py` once before the first edit. It prints the file for the model that is running. If your system prompt names your exact model id, add `--model ID`."""


def clean(data: bytes) -> bytes:
    """Text with plain line ends, so that a checkout that converts them is not taken for an edit."""
    return data if b"\0" in data else data.replace(b"\r\n", b"\n")


def digest(data) -> str:
    return hashlib.sha256(clean(data.encode() if isinstance(data, str) else data)).hexdigest()[:16]


def read(path: Path) -> str:
    """UTF-8 text with plain line ends."""
    try:
        return clean(path.read_bytes()).decode("utf-8")
    except UnicodeDecodeError:
        raise SystemExit(f"{path} is not UTF-8 text; convert it first")


def write(path: Path, text: str) -> None:
    """Write UTF-8 and keep the line ends that the file already has."""
    data = text.encode("utf-8")
    if path.is_file() and b"\r\n" in path.read_bytes():
        data = data.replace(b"\n", b"\r\n")
    path.write_bytes(data)


def manifest(root: Path) -> dict:
    path = root / ".agents/agent-docs.json"
    try:
        return json.loads(read(path))
    except ValueError as error:
        raise SystemExit(f"{path} is damaged ({error}); repair it or restore it from git")


def written_again(folder: str, hosts) -> bool:
    """Whether the readers of a skill folder get a converted skill back from this script."""
    if folder in SKILL_FOLDERS:
        return SKILL_FOLDERS[folder] in hosts
    return any(HOSTS[h]["skills"] == folder for h in hosts if h in HOSTS)


def split_frontmatter(text: str) -> tuple:
    """(frontmatter lines without the fences, body)"""
    match = re.match(r"---\n(.*?)\n---\n+", text, re.S)
    return (match.group(1), text[match.end():]) if match else ("", text)


def field(frontmatter: str, name: str) -> str:
    match = re.search(rf"^{name}:[ \t]*(.+)$", frontmatter, re.M)
    value = match.group(1).strip() if match else ""
    if len(value) > 1 and value[0] == value[-1] == '"':
        try:
            return json.loads(value)
        except ValueError:
            return value[1:-1]
    return value[1:-1].replace("''", "'") if len(value) > 1 and value[0] == value[-1] == "'" else value


def other_keys(frontmatter: str) -> str:
    """The frontmatter without name and description, as written."""
    return re.sub(r"^(name|description):.*\n?(?:[ \t]+.*\n?)*", "", frontmatter, flags=re.M).strip("\n")


def skill_folders(root: Path, config: dict) -> dict:
    """Skill folder -> the variants that read it, most used first."""
    folders, places = {}, {}
    for host, variants in config["hosts"].items():
        name = HOSTS[host]["skills"]
        name = places.setdefault((root / name).resolve(), name)     # one folder may be a link to another
        folder = folders.setdefault(name, [])
        folder += [v for v in variants if v not in folder]
    if "cursor" in config["hosts"]:
        # Cursor reads every skill folder and documents no order between equal
        # names, so all folders must then hold the same text.
        everyone = [v for v in config["variants"] if any(v in f for f in folders.values())]
        folders = {name: everyone for name in folders}
    return folders


def render_skill(source: Path, variants: list, config: dict) -> dict:
    """Relative path -> text, or the Path to copy, for one skill in one host folder."""
    present = [v for v in variants if (source / f"{v}.md").is_file()]
    if not present:
        return {}
    extra = {p.relative_to(source).as_posix(): p for part in COPIED
             for p in sorted((source / part).rglob("*")) if p.is_file() and "__pycache__" not in p.parts}
    if len(present) == 1:
        return {"SKILL.md": read(source / f"{present[0]}.md"), **extra}
    head, _ = split_frontmatter(read(source / f"{present[0]}.md"))
    more = f"{other_keys(head)}\n" if other_keys(head) else ""
    finder = ("~/" if config.get("scope") == "user" else "") + ".agents/tools/notes.py"
    rows = "\n".join(f"- `versions/{v}.md`: {config['variants'][v]['label']}" for v in present)
    explicit = max(present, key=lambda v: config["variants"][v]["explicitness"])
    files = {"SKILL.md": f"""---
name: {field(head, 'name')}
description: {json.dumps(field(head, 'description'), ensure_ascii=False)}
{more}---

This skill has one version per model. Read the one file for your model, then follow it:

{rows}

If you do not know your version, run `python3 {finder} --name`, with `--model ID` added if your system prompt names your exact model id. If that fails or prints a name that is not listed, read `versions/{explicit}.md`.
"""}
    for variant in present:
        files[f"versions/{variant}.md"] = split_frontmatter(read(source / f"{variant}.md"))[1]
    return {**files, **extra}


def claude_block(config: dict, outside: str) -> str:
    variants = config["hosts"]["claude-code"]
    lines = [] if re.search(r"^@(\./)?AGENTS\.md\s*$", outside, re.M) else ["@AGENTS.md", ""]
    lines += ["## Model notes for Claude Code", ""]     # the heading is for Grok, which reads CLAUDE.md too
    if len(variants) == 1:
        return "\n".join([*lines, f"@.agents/models/{variants[0]}.md"])
    lines += ["For Claude models only. Your exact model ID is in your system prompt. Read the one matching file before the first edit:", ""]
    lines += [f"- {config['variants'][v]['label']}: `.agents/models/{v}.md`" for v in variants]
    return "\n".join(lines)


def with_block(text: str, block: str, top: bool) -> str:
    marked = f"{BEGIN}\n{block}\n{END}"
    if BLOCK.search(text):
        return BLOCK.sub(lambda _: marked, text, count=1)
    if not text.strip():
        return marked + "\n"
    return f"{marked}\n\n{text.lstrip()}" if top else f"{text.rstrip()}\n\n{marked}\n"


def without_block(text: str) -> str:
    return re.sub(rf"\n*{BLOCK.pattern}\n*", "\n\n", text, flags=re.S | re.M).strip() + "\n"


def build(root: Path, config: dict) -> dict:
    """Every generated file: relative path -> text, or the Path to copy."""
    files = {}
    sources = root / ".agents/skill-sources"
    for folder, variants in skill_folders(root, config).items():
        for source in sorted(p for p in sources.glob("*") if p.is_dir()):
            for name, text in render_skill(source, variants, config).items():
                files[f"{folder}/{source.name}/{name}"] = text
    if config.get("scope") == "user":       # a home folder gets skills, never project docs
        return files
    for host, variants in config["hosts"].items():
        slot = HOSTS[host]["notes"]
        notes = root / f".agents/models/{variants[0]}.md"
        if slot and len(variants) == 1 and notes.is_file():     # these files cannot choose between models
            files[slot] = read(notes)
    return files


def blocks(root: Path, config: dict) -> dict:
    """AGENTS.md and CLAUDE.md with their marked block brought up to date."""
    out = {}
    if config.get("scope") == "user":
        return out
    agents, claude = root / "AGENTS.md", root / "CLAUDE.md"
    if agents.is_file():
        out["AGENTS.md"] = with_block(read(agents), AGENTS_BLOCK, top=False)
    if "claude-code" in config["hosts"] and claude.resolve() != agents.resolve():   # a link to AGENTS.md already works
        text = read(claude) if claude.is_file() else ""
        out["CLAUDE.md"] = with_block(text, claude_block(config, without_block(text) if BLOCK.search(text) else text), top=True)
    return out


def foreign_link(root: Path, name: str) -> str:
    """The first linked folder on the way to a generated skill file, or an empty string.

    The skill folder itself may be a link. A link further down, or one that
    leaves the project, would send the text to a place that is not ours.
    """
    parts = Path(name).parts
    for depth in range(1, len(parts)):
        folder = root.joinpath(*parts[:depth])
        if folder.is_symlink() and (depth > 2 or root.resolve() not in folder.resolve().parents):
            return Path(*parts[:depth]).as_posix()
    return ""


def sync(root: Path, check: bool = False) -> tuple:
    """(changed paths, problems). With check=True nothing is written."""
    record, config = root / ".agents/agent-docs.json", manifest(root)
    owned, wanted, edits = config.get("generated", {}), build(root, config), blocks(root, config)
    if not check:
        record.write_bytes(record.read_bytes())     # a refused write shows here, before anything has changed
    changed, problems, blocked = [], [], set()
    data = {name: clean(text.read_bytes()) if isinstance(text, Path) else text.encode("utf-8") for name, text in wanted.items()}
    if config.get("scope") != "user":
        problems += [f".agents/models/{v}.md is missing; run install again" for v in config["variants"]
                     if not (root / f".agents/models/{v}.md").is_file()]
    links = {name: foreign_link(root, name) for name in wanted}
    for link in sorted(set(filter(None, links.values()))):
        inside = root.resolve() in (root / link).resolve().parents
        problems.append(f"{link} is a link to another skill folder; delete the link if git can bring it back "
                        "or the user agrees, then sync again" if inside else
                        f"{link} is a link out of this project, so nothing was generated there; ask before replacing it with a folder")
    blocked |= {name for name, link in links.items() if link}
    if (root / "CLAUDE.md").is_symlink() and "CLAUDE.md" in edits and root.resolve() not in (root / "CLAUDE.md").resolve().parents:
        problems.append("CLAUDE.md is a link out of the project; make it a file of its own, then sync again")
        del edits["CLAUDE.md"]
    known = {}      # by real path, because one file can have two names through a linked folder
    for name, value in owned.items():
        known.setdefault((root / name).resolve(), set()).add(value)
    for name in [n for n in wanted if n not in blocked]:
        path = root / name
        mine = known.get(path.resolve(), set())
        if path.is_file() and clean(path.read_bytes()) != data[name] and digest(path.read_bytes()) not in mine:
            what = "was edited after it was generated" if mine else "already exists"
            problems.append(f"{name} {what}; move its content into .agents/, "
                            "delete the file if git can bring it back or the user agrees, then sync again")
            blocked.add(name)
            if name.endswith("/SKILL.md") and not mine:     # someone else's skill: keep out of its folder
                blocked |= {other for other in wanted if other.startswith(name[:-len("SKILL.md")])}
    for name, text in wanted.items():
        path = root / name
        if name in blocked or (path.is_file() and clean(path.read_bytes()) == data[name]):
            continue
        changed.append(name)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.read_bytes() if isinstance(text, Path) else data[name])
            if isinstance(text, Path):
                shutil.copymode(text, path)     # scripts stay executable
    places = {(root / name).resolve() for name in wanted}
    for name in [n for n in owned if n not in wanted]:
        path = root / name
        if path.resolve() in places:        # the same file under its other name, through a linked folder
            continue
        if path.is_file() and digest(path.read_bytes()) == owned[name]:
            changed.append(f"{name} (removed)")
            if not check:
                path.unlink()
                _prune(path.parent, root)
    for name, text in edits.items():
        path = root / name
        if not path.is_file() or read(path) != text:
            changed.append(name)
            if not check:
                write(path, text)
    if not check:
        config["generated"] = {n: owned.get(n) if n in blocked else digest(data[n])
                               for n in wanted if n not in blocked or n in owned}
        text = json.dumps(config, indent=2, ensure_ascii=False) + "\n"
        if text != read(record):
            write(record, text)
    return changed, problems


def refused(error: PermissionError) -> str:
    return (f"{error.filename}: write refused. Codex's default sandbox makes .agents/ "
            "read-only; ask for approval to run this command outside the sandbox")


def _prune(folder: Path, root: Path) -> None:
    while folder != root and folder.is_dir() and not folder.is_symlink() and not any(folder.iterdir()):
        folder.rmdir()
        folder = folder.parent


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    try:
        changed, problems = sync(root, args.check)
    except PermissionError as error:
        sys.exit(refused(error))
    for name in changed:
        print(f"{'out of date' if args.check else 'wrote'}: {name}")
    for problem in problems:
        print(f"problem: {problem}")
    if not changed and not problems:
        print("everything is up to date")
    return 1 if problems or (args.check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
