"""Choose the variants for a project from its use, and install, renew or remove the format."""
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
USER_SKILLS = ("roll-out-agent-docs", *PROJECT_SKILLS)
TOOLS = ("notes.py", "sync.py", "check.py")


def choose(rows: list, latest: str, placed: dict = {}) -> tuple:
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
        variant = registry.resolve(row["model"], placed)["variant"]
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


def plan(project: dict, place: dict = {}) -> dict:
    """What a rollout would do in one scanned project. Reads only."""
    root = Path(project["path"])
    rows, placed = project["models"], {**placed_here(root), **place}
    latest = max((r["last_used"] for r in rows), default="")
    hosts, skipped = choose(rows, latest, placed) if rows else ({}, [])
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
    models = {r["model"]: registry.resolve(r["model"], placed) for r in rows}
    used = [f"{r['model']} in {r['host']} ({r['sessions']} sessions, {r['subagent_sessions']} subagents)" for r in rows if r not in skipped]
    return {"path": str(root), "kind": project["kind"], "installed": manifest.is_file(), "damaged": damaged, "hosts": hosts or earlier,
            "models": models, "used": used, "skipped": [f"{r['model']} in {r['host']}, last used {r['last_used']}" for r in skipped],
            "unchecked": sorted(m for m, found in models.items() if found["fit"] == "name"),
            "files": files, "own_skills": names}


def placed_here(root: Path) -> dict:
    """The models that somebody placed by hand in this project: id -> variant."""
    try:
        placed = sync.manifest(root).get("placed", {}) if (root / ".agents/agent-docs.json").is_file() else {}
    except SystemExit:      # damaged; plan and install say so themselves
        return {}
    return {name: registry.current(variant) for name, variant in placed.items() if registry.current(variant)}


def unconverted(root: Path) -> list:
    """Skills of the project that only some of the installed hosts can load, because they have no source yet."""
    if not (root / ".agents/agent-docs.json").is_file():
        return []
    skills = plan({"path": str(root), "kind": "repo", "models": []})["own_skills"]
    names = [s.split(" (")[0] for s in skills if "a place outside the project" not in s]
    return [n for n in names if not (root / ".agents/skill-sources" / n.rsplit("/", 1)[-1]).is_dir()]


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
    for language, line in check.code_and_text(text):
        if language is not None:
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
    places, commands = check.places(text), _one_line(text)
    lost = {}
    for name in ("AGENTS.md", "CLAUDE.md"):
        for sentence, exact in _statements(sync.without_block(_committed(root, name))):
            words = set() if exact == [sentence] else check.words(sentence)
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


SOURCES = re.compile(r" ?\[(?:[A-Za-z]+-?\d+)(?:, [A-Za-z]+-?\d+)*\]")      # evidence ids lead nowhere outside this repository


def notes_for(variant: str) -> str:
    """The working notes of a model: those of its grade, then its own lines. The comments with the reasons stay here."""
    names = dict.fromkeys((registry.VARIANTS[variant]["grade"], variant))
    text = "".join(sync.read(REPO / f"format/notes/{name}.md") if name in registry.GRADES else "\nFor your model in particular:\n\n"
                   + sync.read(REPO / f"format/notes/{name}.md") for name in names)
    return re.sub(r"<!--.*?-->\n", "", text, flags=re.S)


def _sources(variants: list, user: bool) -> dict:
    """Files copied from this repository: path under .agents/ -> text."""
    grades = [g for g in registry.GRADES if g in {registry.VARIANTS[v]["grade"] for v in variants}]
    files = {f"tools/{name}": sync.read(REPO / "tools" / name) for name in TOOLS}
    for name in ("docs.md", "skills.md", *(f"skill/{grade}.md" for grade in grades)):
        files[f"format/{name}"] = SOURCES.sub("", sync.read(REPO / "format" / name))
    for skill in USER_SKILLS if user else PROJECT_SKILLS:
        for name in dict.fromkeys([*grades, *variants]):
            if (REPO / f"skills/{skill}/{name}.md").is_file():
                files[f"skill-sources/{skill}/{name}.md"] = sync.read(REPO / f"skills/{skill}/{name}.md")
    if not user:
        files.update({f"models/{variant}.md": notes_for(variant) for variant in variants})
    return files


def outdated(root: Path) -> bool:
    """Whether an earlier version of this repository, with other names, set up this folder."""
    return (root / ".agents/agent-docs.json").is_file() and "registry" not in sync.manifest(root)


def _aside(path: Path, root: Path, what: str) -> str:
    """Rename a file that is not used any more to a free name. Returns what is left to do by hand."""
    old = path.relative_to(root).as_posix()
    held = "; git still holds it as it was, so this needs no question" if _committed(root, old) == sync.read(path) else ""
    names = [f"{path.stem}.old{n}{path.suffix}" for n in ("", *(f"-{i}" for i in range(2, 100)))]
    new = next(path.with_name(n) for n in names if not path.with_name(n).exists())
    path.rename(new)
    return f"{new.relative_to(root).as_posix()}: {what}, then delete the file{held}"


def _old_notes(root: Path, config: dict) -> list:
    """Notes that a project filled in for the earlier format. Returns what is left to do by hand."""
    left, created = [], config.get("created", {})
    for name in [n for n in created if n.startswith(".agents/models/")]:
        path = root / name
        known = created.pop(name)
        if not path.is_file():
            continue
        if digest(path.read_bytes()) == known:      # nobody had filled it in
            path.unlink()
        elif path.stem not in registry.VARIANTS or sync.read(path) != notes_for(path.stem):     # an upgrade that broke off has written those
            left.append(_aside(path, root, "the notes need no filling any more. Move what it says about this project to AGENTS.md"))
    return left


def _old_versions(root: Path, config: dict) -> tuple:
    """Rename versions of the project's own skills that have names of the earlier format. Returns (renamed, left to do by hand)."""
    renamed, left, ours = [], [], {*USER_SKILLS, *(n.split("/")[1] for n in config.get("installed", {}) if n.startswith("skill-sources/"))}
    used = [v for variants in config.get("hosts", {}).values() for v in variants if v in registry.FORMERLY]
    for skill in sorted(p for p in (root / ".agents/skill-sources").glob("*") if p.is_dir() and p.name not in ours):
        for old in dict.fromkeys([*used, *registry.FORMERLY]):
            path, new = skill / f"{old}.md", skill / f"{registry.FORMERLY[old]}.md"
            if path.is_file() and new.exists():
                left.append(f"{path.relative_to(root).as_posix()}: {new.name} now serves these models. Move over what it lacks, then delete the file")
            elif path.is_file():
                path.rename(new)
                renamed.append(f"{new.relative_to(root).as_posix()} (was {path.name})")
    return renamed, left


def check_target(root: Path) -> None:
    """Stop before the first write where one would go to the wrong file or fail half way."""
    agents, claude = root / "AGENTS.md", root / "CLAUDE.md"
    if (root / ".agents/agent-docs.json").is_file():
        sync.manifest(root)
    elif (root / ".agents/tools/sync.py").is_file():
        raise SystemExit(f"{root / '.agents'} has the tools of this format but no agent-docs.json. Restore that file from git, "
                         "or move .agents/tools away if it is a leftover")
    for skill in sorted((root / ".agents/skill-sources").glob("*")):
        old = [f"{name}.md to {new}.md" for name, new in registry.FORMERLY.items() if (skill / f"{name}.md").is_file() and not (skill / f"{new}.md").exists()]
        if old and root.resolve() not in skill.resolve().parents:
            raise SystemExit(f"{skill} is a link out of this project, and its versions have names of an earlier format. "
                             f"Rename them there first: {', '.join(old)}. If two get the same name, keep the better one")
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
    """The hosts of an earlier install with today's names of their variants."""
    if not (root / ".agents/agent-docs.json").is_file():
        return {}
    old = {h: list(dict.fromkeys(filter(None, map(registry.current, variants))))
           for h, variants in sync.manifest(root).get("hosts", {}).items() if h in sync.HOSTS}
    return {h: variants for h, variants in old.items() if variants}


def install(root: Path, hosts: dict, user: bool = False, place: dict = {}) -> tuple:
    """Install or refresh. Returns (written, kept, problems). place: model id -> variant, chosen by hand.

    Files that came from here and are unchanged since are refreshed. Anything
    else that already exists is kept and reported.
    """
    base = root / ".agents"
    manifest = base / "agent-docs.json"
    if not user:
        check_target(root)
    config = sync.manifest(root) if manifest.is_file() else {}
    gone = sorted({n for h, v in config.get("hosts", {}).items() for n in ([h] if h not in sync.HOSTS else v)
                   if n not in sync.HOSTS and not registry.current(n)})
    upgrade = manifest.is_file() and "registry" not in config
    left = _old_notes(root, config) if upgrade else []
    written, more = _old_versions(root, config)
    left += more
    merged = installed_hosts(root)
    for host, variants in hosts.items():
        merged[host] = list(dict.fromkeys([*variants, *merged.get(host, [])]))
    order = [v for host in merged.values() for v in host]
    variants = sorted(set(order), key=list(registry.VARIANTS).index)
    installed, created = config.get("installed", {}), config.get("created", {})
    kept = []

    sources = _sources(variants, user)
    for name, text in sources.items():
        path = base / name
        if path.is_file() and sync.read(path) != text and installed.get(name) != digest(path.read_bytes()):
            if not (upgrade and name.startswith(("tools/", "format/"))):
                kept.append(f".agents/{name}")
                continue
            # an earlier tool cannot read what is written below, and an earlier format contradicts the skills
            left.append(_aside(path, root, "it was changed here and is replaced. Move over what you still need"))
        if not path.is_file() or sync.read(path) != text:
            path.parent.mkdir(parents=True, exist_ok=True)
            sync.write(path, text)
            written.append(f".agents/{name}")
        installed[name] = digest(text)
    for name in [n for n in installed if n not in sources]:     # came from here once, and is not needed any more
        path, known = base / name, installed.pop(name)
        if path.is_file() and digest(path.read_bytes()) == known:
            path.unlink()
            sync._prune(path.parent, root)
            written.append(f".agents/{name} (removed)")
        elif path.is_file():
            left.append(_aside(path, root, "it was changed here and is not used any more. Move over what you still need"))

    if not user and not (root / "AGENTS.md").exists():
        text = re.sub(r"\A> Template\..*?\n\n", "", sync.read(REPO / "format/AGENTS.template.md"), flags=re.S)
        sync.write(root / "AGENTS.md", text)
        written.append("AGENTS.md")
        created["AGENTS.md"] = digest(text)

    config.update({
        "source": {"repository": URL, "commit": _commit()},
        "scope": "user" if user else "project",
        "hosts": merged,
        "grades": registry.GRADES,
        "registry": registry.table(),
        "placed": {**placed_here(root), **place},
        "installed": installed,
        "created": created,
        "generated": config.get("generated", {}),
    })
    for name in ("fallback", "variants"):       # of the earlier format
        config.pop(name, None)
    manifest.parent.mkdir(parents=True, exist_ok=True)
    sync.write(manifest, json.dumps(config, indent=2, ensure_ascii=False) + "\n")
    changed, problems = sync.sync(root)
    problems += left + [f"'{name}' is not in this repository any more; its files stay, and nothing is generated for it" for name in gone]
    return list(dict.fromkeys(written + changed)), kept, problems


def uninstall(root: Path) -> tuple:
    """Remove what install wrote and nobody changed. Returns (removed, left).

    The project's own skills keep their generated folders: hosts still read them.
    """
    base = root / ".agents"
    config = sync.manifest(root)
    docs = {}
    for name in ("AGENTS.md", "CLAUDE.md"):         # read before anything is deleted; one may be a link to the other
        if (root / name).is_file() and (root / name).resolve() not in {(root / n).resolve() for n in docs}:
            docs[name] = sync.read(root / name)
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
        linked = (root / name).is_symlink()
        if linked and root.resolve() not in (root / name).resolve().parents:
            left.append(f"{name}: a link out of the project; take the marked block out of the file there")
            continue
        rest = sync.without_block(text)
        if name == "AGENTS.md" and digest(rest) == created.get(name):
            rest = ""
        # Claude Code reads AGENTS.md by itself only where there is no CLAUDE.md.
        elif name == "CLAUDE.md" and rest.strip() and (root / "AGENTS.md").is_file() and "@AGENTS.md" not in rest:
            rest = f"@AGENTS.md\n\n{rest}"
            left.append("CLAUDE.md: your lines, and an import of AGENTS.md")
        if rest.strip() or linked:
            sync.write(root / name, rest)
            removed.append(f"{name} (marked block)")
        else:
            (root / name).unlink()
            removed.append(name)
    (base / "agent-docs.json").unlink()
    shutil.rmtree(base / "tools/__pycache__", ignore_errors=True)
    for folder in (base / "tools", base):
        sync._prune(folder, root)
    left += [p.relative_to(root).as_posix() for p in sorted(base.rglob("*")) if p.is_file() and p.relative_to(root).as_posix() not in left]
    return removed, left
