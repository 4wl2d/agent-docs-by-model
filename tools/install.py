"""Choose variants for a project from its usage, and install or remove the format."""
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import check
import registry
import sync
from sync import digest

REPO = registry.REPO
URL = "https://github.com/4wl2d/agent-docs-by-model"
PROJECT_SKILLS = ("write-agent-docs", "write-agent-skill")
USER_SKILLS = ("roll-out-agent-docs", "write-agent-docs", "write-agent-skill", "add-model-variant")
TOOLS = ("notes.py", "sync.py", "check.py")
FILLER = {w[:5] for w in ("and any are before can for from has have into its not only that the them then there these they this use used "
                          "when which with you your always never important must").split()}


def choose(rows: list, latest: str) -> tuple:
    """(host -> variants by use, skipped rows) from the scan rows of one project.

    A model counts when it led two sessions, ran three subagents, or was used
    on the latest active day. A host where nothing passes keeps its top model.
    """
    def counts(row):
        return row["sessions"] >= 2 or row["subagent_sessions"] >= 3 or row["last_used"] == latest

    rows = sorted(rows, key=lambda r: (-r["sessions"], -r["subagent_sessions"]))
    kept = [r for r in rows if counts(r)]
    kept += [r for i, r in enumerate(rows) if r["host"] not in {k["host"] for k in kept + rows[:i]}]
    hosts = {}
    for row in sorted(kept, key=lambda r: (-r["sessions"], -r["subagent_sessions"])):
        variants = hosts.setdefault(row["host"], [])
        variant = registry.resolve(row["model"])["variant"]
        if variant not in variants:
            variants.append(variant)
    return hosts, [r for r in rows if r not in kept]


def main_models(models: list) -> dict:
    """host -> variants for a project without sessions: the machine's three most used models."""
    hosts = {}
    for row in [m for m in models if m["sessions"]][:3]:
        for host in row["hosts"]:
            variants, variant = hosts.setdefault(host, []), registry.resolve(row["model"])["variant"]
            if variant not in variants:
                variants.append(variant)
    return hosts


def plan(project: dict) -> dict:
    """What a rollout would do in one scanned project. Reads only."""
    root = Path(project["path"])
    rows = project["models"]
    latest = max((r["last_used"] for r in rows), default="")
    hosts, skipped = choose(rows, latest) if rows else ({}, [])
    files = {}
    for name in ("AGENTS.md", "CLAUDE.md"):
        path = root / name
        files[name] = "link" if path.is_symlink() else "exists" if path.is_file() else "absent"
    skills = sorted({p.parent for folder in {h["skills"] for h in sync.HOSTS.values()} | set(sync.SKILL_FOLDERS)
                     for p in root.glob(f"{folder}/*/SKILL.md")})
    manifest, damaged = root / ".agents/agent-docs.json", ""
    if manifest.is_file():
        try:
            generated = {(root / name).resolve() for name in sync.manifest(root).get("generated", {})}
            skills = [s for s in skills if (s / "SKILL.md").resolve() not in generated]
        except SystemExit as error:
            damaged = str(error)
    earlier = {} if damaged else installed_hosts(root)
    present = {**earlier, **hosts}
    names = []
    for skill in skills:
        name = _name(skill, root)
        if present and not sync.written_again(skill.parent.relative_to(root).as_posix(), present):
            name += (" (this link stays: its host is not installed here)" if " (link to " in name else
                     " (convert it, but this folder stays: its host is not installed here)")
        names.append(name)
    models = {r["model"]: registry.resolve(r["model"]) for r in rows}
    used = [f"{r['model']} in {r['host']} ({r['sessions']} sessions, {r['subagent_sessions']} subagents)" for r in rows if r not in skipped]
    return {"path": str(root), "kind": project["kind"], "installed": manifest.is_file(), "damaged": damaged, "hosts": hosts or earlier,
            "models": models, "used": used, "skipped": [f"{r['model']} in {r['host']}, last used {r['last_used']}" for r in skipped],
            "unchecked": sorted(m for m in models if not registry.known(m)),
            "files": files, "own_skills": names}


def unconverted(root: Path) -> list:
    """Skills of the project that only some of the installed hosts can load, because they have no source yet."""
    if not (root / ".agents/agent-docs.json").is_file():
        return []
    skills = plan({"path": str(root), "kind": "repo", "models": []})["own_skills"]
    names = [s.split(" (")[0] for s in skills if "a place outside the project" not in s]
    return [n for n in names if not (root / ".agents/skill-sources" / n.rsplit("/", 1)[-1]).is_dir()]


CJK = re.compile("[\u3040-\u30ff\u3400-\u9fff]")       # written without spaces, so each character counts as a word


def _words(text: str) -> set:
    """The words that carry the content, cut to five letters so that `cent` finds `cents`. Paths and identifiers stay whole."""
    words = {w.strip("./-") for w in re.findall(r"[^\W\d_][\w./-]{2,}", CJK.sub(" ", text.lower()))}
    return ({w if re.search(r"[./_]", w) else w[:5] for w in words} | set(CJK.findall(text))) - FILLER


def _committed(root: Path, name: str) -> str:
    """A file as the last commit holds it, read through a link; "" if git has none."""
    places, real = [(root, name)], (root / name).resolve()
    if (root / name).is_symlink() and root.resolve() in real.parents:
        places.append((real.parent, real.name))     # git does not follow a link into a submodule
    for folder, file in places:
        try:
            run = subprocess.run(["git", "-C", str(folder), "cat-file", "--batch", "--follow-symlinks"], input=f"HEAD:./{file}\n".encode(), capture_output=True)
        except (FileNotFoundError, NotADirectoryError):
            return ""
        head, _, body = run.stdout.partition(b"\n")
        if re.fullmatch(rb"\w+ blob \d+", head):
            return sync.clean(body[:-1]).decode("utf-8", "replace")
    return ""


def _one_line(text: str) -> str:
    """Commands compare without their line breaks."""
    return " ".join(re.sub(r"\\\n", " ", text).split())


def _statements(text: str):
    """(sentence, what has to occur word for word) for each sentence outside headings, and each command in a code block."""
    fence = ""
    for line in map(str.strip, re.sub(r"\\\n", " ", text).splitlines()):
        mark = re.match(r"(`{3,}|~{3,})[^`]*$", line)
        if mark and not fence:
            fence = mark[1]
        elif fence and re.fullmatch(rf"{fence[0]}{{{len(fence)},}}", line):
            fence = ""
        elif fence:
            command = re.sub(r"^\$ ", "", re.split(r"\s#", line)[0].strip())
            if command and not re.search(r"^#|[│├└]", command):
                yield line, [command]
        elif not line.startswith("#") and line != "@AGENTS.md":
            for sentence in re.split(r"(?<=[.!?])\s+(?=[^\W\d_a-z])|(?<=[。！？])", line):
                yield sentence, re.findall(r"`([^`]+)`", sentence)


def lost_lines(root: Path) -> list:
    """What the committed AGENTS.md and CLAUDE.md said and neither file says now, nor a nested AGENTS.md.

    A sentence counts as kept if half of its words stand together in three lines
    and its code spans occur somewhere. So this can miss a loss.
    """
    files = [root / "AGENTS.md", root / "CLAUDE.md", *check.nested_docs(root)]
    text = "\n".join(sync.without_block(f.read_text(encoding="utf-8", errors="replace")) for f in files if f.is_file())
    lines, commands = text.splitlines(), _one_line(text)
    places = [_words(" ".join(lines[i:i + 3])) for i in range(len(lines))]
    lost = {}
    for name in ("AGENTS.md", "CLAUDE.md"):
        for sentence, exact in _statements(sync.without_block(_committed(root, name))):
            words = set() if exact == [sentence] else _words(sentence)
            if any(_one_line(e) not in commands for e in exact) or words and all(len(words & place) * 2 < len(words) for place in places):
                lost.setdefault(sentence, name)
    return [f"{name}: {sentence}" for sentence, name in lost.items()]


def _name(folder: Path, root: Path) -> str:
    """A skill folder's path in the project, with the place it really is in if that differs."""
    name, real = folder.relative_to(root).as_posix(), folder.resolve()
    if real == root.resolve() / name:
        return name
    inside = root.resolve() in real.parents
    return f"{name} (link to {real.relative_to(root.resolve()).as_posix() if inside else 'a place outside the project'})"


def _commit() -> str:
    run = subprocess.run(["git", "-C", str(REPO), "rev-parse", "--short", "HEAD"], capture_output=True, text=True)
    return run.stdout.strip() if run.returncode == 0 else ""


def _sources(variants: list, skills: tuple) -> dict:
    """Files copied from this repository: path under .agents/ -> text."""
    files = {f"tools/{name}": sync.read(REPO / "tools" / name) for name in TOOLS}
    for name in ("docs.md", "skills.md"):
        files[f"format/{name}"] = sync.read(REPO / "format" / name)
    for variant in variants:
        for path in sorted((REPO / "variants" / variant).glob("*.md")):
            files[f"format/{variant}/{path.name}"] = sync.read(path)
    for skill in skills:
        folder = REPO / "skills" / skill
        files[f"skill-sources/{skill}/contract.md"] = sync.read(folder / "contract.md")
        for variant in variants:
            if (folder / f"{variant}.md").is_file():
                files[f"skill-sources/{skill}/{variant}.md"] = sync.read(folder / f"{variant}.md")
    return files


def check_target(root: Path) -> None:
    """Stop before the first write where one would go to the wrong file or fail half way."""
    agents, claude = root / "AGENTS.md", root / "CLAUDE.md"
    if (root / ".agents/agent-docs.json").is_file():
        sync.manifest(root)
    for path in (agents, claude):
        if path.is_file():
            sync.read(path)
    if agents.is_symlink() and (not agents.exists() or root.resolve() not in agents.resolve().parents
                                or agents.resolve() == claude.resolve()):
        raise SystemExit(f"{agents} is a link to {agents.resolve()}. Turn it round: move the text to a real AGENTS.md "
                         "and let install write CLAUDE.md, which imports it")


def save_copies(root: Path) -> str:
    """Copy the docs that git does not hold as they are now. Returns the folder, or an empty string."""
    folder = ""
    for name in ("AGENTS.md", "CLAUDE.md"):
        if not (root / name).is_file():
            continue
        path, real = root / name, (root / name).resolve()
        if root.resolve() in real.parents:      # git status on a link says nothing about the file behind it, which can be in a submodule
            path = real
        run = subprocess.run(["git", "-C", str(path.parent), "status", "--short", "--ignored", "--", path.name], capture_output=True, text=True)
        if run.returncode or run.stdout.strip():
            folder = folder or tempfile.mkdtemp(prefix="agent-docs-before-")
            shutil.copyfile(root / name, Path(folder) / name)
    return folder


def installed_hosts(root: Path) -> dict:
    """The hosts and variants of an earlier install, without those that this repository no longer has."""
    if not (root / ".agents/agent-docs.json").is_file():
        return {}
    old = {h: [v for v in variants if v in registry.VARIANTS]
           for h, variants in sync.manifest(root).get("hosts", {}).items() if h in sync.HOSTS}
    return {h: variants for h, variants in old.items() if variants}


def install(root: Path, hosts: dict, user: bool = False) -> tuple:
    """Install or refresh. Returns (written, kept, problems).

    Files that came from here and are unchanged since are refreshed. Anything
    else that already exists is kept and reported.
    """
    base = root / ".agents"
    manifest = base / "agent-docs.json"
    if not user:
        check_target(root)
    config = sync.manifest(root) if manifest.is_file() else {}
    gone = sorted({n for h, v in config.get("hosts", {}).items() for n in ([h] if h not in sync.HOSTS else v)
                   if n not in sync.HOSTS and n not in registry.VARIANTS})
    merged = {h: [v for v in old if v in registry.VARIANTS] for h, old in config.get("hosts", {}).items() if h in sync.HOSTS}
    merged = {h: v for h, v in merged.items() if v}
    for host, variants in hosts.items():
        merged[host] = [*variants, *(v for v in merged.get(host, []) if v not in variants)]
    order = [v for host in merged.values() for v in host]
    variants = sorted(set(order), key=list(registry.VARIANTS).index)
    installed, created = config.get("installed", {}), config.get("created", {})
    written, kept = [], []

    for name, text in _sources(variants, USER_SKILLS if user else PROJECT_SKILLS).items():
        path = base / name
        if path.is_file() and sync.read(path) != text and installed.get(name) != digest(path.read_bytes()):
            kept.append(f".agents/{name}")
            continue
        if not path.is_file() or sync.read(path) != text:
            path.parent.mkdir(parents=True, exist_ok=True)
            sync.write(path, text)
            written.append(f".agents/{name}")
        installed[name] = digest(text)

    if not user:
        for variant in variants:
            notes = base / f"models/{variant}.md"
            if not notes.exists():
                notes.parent.mkdir(parents=True, exist_ok=True)
                sync.write(notes, _template(REPO / "variants" / variant / "model-notes.md"))
                written.append(f".agents/models/{variant}.md")
                created[f".agents/models/{variant}.md"] = digest(notes.read_bytes())
        if not (root / "AGENTS.md").exists():
            text = _template(REPO / "format/AGENTS.template.md").strip() + "\n"
            sync.write(root / "AGENTS.md", text)
            written.append("AGENTS.md")
            created["AGENTS.md"] = digest(text)

    config.update({
        "source": {"repository": URL, "commit": _commit()},
        "scope": "user" if user else "project",
        "hosts": merged,
        # the most explicit text; between equals, the one without a vendor's corrections
        "fallback": max(variants, key=lambda v: (registry.VARIANTS[v]["explicitness"], v.startswith("hosted-"))),
        "variants": {v: registry.project_entry(v) for v in variants},
        "installed": installed,
        "created": created,
        "generated": config.get("generated", {}),
    })
    manifest.parent.mkdir(parents=True, exist_ok=True)
    sync.write(manifest, json.dumps(config, indent=2, ensure_ascii=False) + "\n")
    changed, problems = sync.sync(root)
    problems += [f"'{name}' is not in this repository any more; its files stay, and nothing is generated for it" for name in gone]
    return list(dict.fromkeys(written + changed)), kept, problems


def _template(path: Path) -> str:
    """A template without the note that explains it to the author."""
    return re.sub(r"\A> Template\..*?\n\n", "", sync.read(path), flags=re.S)


def uninstall(root: Path) -> tuple:
    """Remove what install wrote and nobody changed. Returns (removed, left).

    The project's own skills keep their generated folders: hosts still read them.
    """
    base = root / ".agents"
    config = sync.manifest(root)
    docs = {name: sync.read(root / name) for name in ("AGENTS.md", "CLAUDE.md")     # read before anything is deleted
            if (root / name).is_file() and not (root / name).is_symlink()}
    removed, created = [], config.get("created", {})
    ours = {n.split("/")[1] for n in config["installed"] if n.startswith("skill-sources/")}
    slots = {h["notes"] for h in sync.HOSTS.values()}
    generated = {n: h for n, h in config["generated"].items() if n in slots or n.split("/")[2] in ours}
    left = [n for n in config["generated"] if n not in generated]
    owned = {**generated, **{f".agents/{n}": h for n, h in config["installed"].items()},
             **{n: h for n, h in created.items() if n != "AGENTS.md"}}
    for name, known in owned.items():
        path = root / name
        if not path.is_file():
            continue
        if digest(path.read_bytes()) == known:
            path.unlink()
            sync._prune(path.parent, root)
            removed.append(name)
        else:
            left.append(name)
    for name, text in docs.items():
        if not sync.BLOCK.search(text):
            continue
        rest = sync.without_block(text)
        if name == "AGENTS.md" and digest(rest) == created.get(name):
            rest = ""
        # Claude Code reads AGENTS.md by itself only where there is no CLAUDE.md.
        elif name == "CLAUDE.md" and rest.strip() and (root / "AGENTS.md").is_file() and "@AGENTS.md" not in rest:
            rest = f"@AGENTS.md\n\n{rest}"
            left.append("CLAUDE.md: your lines, and an import of AGENTS.md")
        if rest.strip():
            sync.write(root / name, rest)
            removed.append(f"{name} (marked block)")
        else:
            (root / name).unlink()
            removed.append(name)
    (base / "agent-docs.json").unlink()
    shutil.rmtree(base / "tools/__pycache__", ignore_errors=True)
    sync._prune(base / "tools", root)
    left += [p.relative_to(root).as_posix() for p in sorted(base.rglob("*")) if p.is_file() and p.relative_to(root).as_posix() not in left]
    return removed, left
