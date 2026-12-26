"""Find which models were used recently, in which host and which project.

Reads session metadata only: model id, working folder, time and role. It never
returns prompts, replies, titles, keys or any other session content, and it
opens every store read-only.

Each reader yields Use records. Add a host by writing one reader and listing it
in READERS (see docs/hosts.md, "Add a host").
"""
import json
import os
import re
import sqlite3
import subprocess
import tempfile
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, NamedTuple, Optional
from urllib.parse import unquote, urlparse

from notes import codex_store, open_modes

HOME = Path.home()
WINDOW = 256 * 1024     # bytes read at each sampled position of a large transcript
WINDOWS = 10            # sampled positions per large transcript
NOT_MODELS = {"", "<synthetic>", "default", "auto", "unknown", "none"}
DAMAGED = (OSError, AttributeError, KeyError, TypeError, ValueError, sqlite3.Error)
seen_by_reader = Counter()      # files sampled, records unreadable, stores locked; reset for each host


class Use(NamedTuple):
    host: str
    model: str
    cwd: str            # "" when the host does not record it
    when: float         # epoch seconds of the last use seen
    session: str
    role: str           # "main" or "subagent"
    origin: str = ""    # git remote, when the host records it


class HostReport(dict):
    """Status of one host store: ok, absent, or error with a note."""


def _env_dir(var: str, default: str) -> Path:
    return Path(os.environ.get(var) or HOME / default).expanduser()


def _sqlite(path: Path) -> sqlite3.Connection:
    """Open read-only and leave no files behind. A locked store is read without its newest rows."""
    modes = open_modes(path)
    for mode in modes:
        db = sqlite3.connect(path.resolve().as_uri() + mode, uri=True, timeout=3)
        db.text_factory = lambda raw: raw.decode("utf-8", "replace")
        try:
            db.execute("select 1 from sqlite_master limit 1").fetchone()
        except sqlite3.OperationalError:
            if mode == modes[-1]:
                raise
            continue
        seen_by_reader["locked"] += mode != modes[0]
        return db


def _columns(db: sqlite3.Connection, table: str) -> set:
    return {row[1] for row in db.execute(f"pragma table_info({table})")}


def _epoch(value) -> float:
    """Seconds from an ISO string, seconds, or milliseconds."""
    if value is None or value == "":
        return 0.0
    if isinstance(value, (int, float)):
        return value / 1000 if value > 1e11 else float(value)
    try:
        return datetime.fromisoformat(re.sub(r"\.\d+", "", value).replace("Z", "+00:00")).timestamp()
    except ValueError:
        return 0.0


def _json(text) -> dict:
    try:
        value = json.loads(text)
    except (TypeError, ValueError):
        return {}
    return value if isinstance(value, dict) else {}


def _each(items, one) -> List[Use]:
    """one(item) for every item. A damaged one is counted and left out."""
    def safe(item):
        try:
            return list(one(item))
        except DAMAGED:
            seen_by_reader["damaged"] += 1
            return []

    with ThreadPoolExecutor(8) as pool:
        return [use for batch in pool.map(safe, items) for use in batch]


def _changed_since(paths, since: float) -> List[Path]:
    """The files with a change in the period. A dangling link counts as damaged."""
    out = []
    for path in paths:
        try:
            if path.stat().st_mtime >= since:
                out.append(path)
        except OSError:
            seen_by_reader["damaged"] += 1
    return out


def _sampled_lines(path: Path, full: bool) -> Iterable[bytes]:
    """Complete lines of a file: all of a small one, spread windows of a large one."""
    size = path.stat().st_size
    with path.open("rb") as handle:
        if full or size <= WINDOW * WINDOWS:
            yield from handle
            return
        seen_by_reader["sampled"] += 1
        step = (size - WINDOW) / (WINDOWS - 1)
        for index in range(WINDOWS):
            start = int(index * step)
            handle.seek(start)
            lines = handle.read(WINDOW).split(b"\n")
            # The first and last pieces are cut lines, except at the file's own ends.
            yield from lines[0 if start == 0 else 1:None if start + WINDOW >= size else -1]


# --- readers -----------------------------------------------------------------

def read_claude_code(since: float, full: bool):
    root = _env_dir("CLAUDE_CONFIG_DIR", ".claude") / "projects"
    if not root.is_dir():
        return None

    def one(path: Path) -> List[Use]:
        found = {}
        nested = "subagents" in path.parts
        for line in _sampled_lines(path, full):
            if b'"type":"assistant"' not in line:
                continue
            row = _json(line)
            if row.get("type") != "assistant":
                continue
            message = row.get("message")
            model = (message.get("model") if isinstance(message, dict) else "") or ""
            when = _epoch(row.get("timestamp"))
            if when < since:
                continue
            role = "subagent" if nested or row.get("isSidechain") else "main"
            key = (model, row.get("cwd") or "", role)
            found[key] = max(when, found.get(key, 0))
        return [Use("claude-code", m, c, w, path.stem, r) for (m, c, r), w in found.items()]

    files = _changed_since((p for p in root.rglob("*.jsonl") if p.name != "journal.jsonl"), since)
    return _each(files, one), ""


def read_codex(since: float, full: bool):
    store = codex_store(_env_dir("CODEX_HOME", ".codex"))
    if not store:
        return None
    db = _sqlite(store)
    have = _columns(db, "threads")
    pick = [c if c in have else f"'' as {c}" for c in
            ("id", "model", "cwd", "updated_at", "source", "thread_source", "git_origin_url", "rollout_path", "tokens_used")]
    empty = Counter()

    def one(row):
        tid, model, cwd, when, source, tsource, origin, rollout, tokens = row
        if not model:
            if not tokens:          # opened but never ran a turn: no model was used
                empty["never ran a turn"] += 1
                return
            model = _codex_rollout_model(rollout, full)
            if not model:
                empty["ran without a recorded model"] += 1
                return
        role = "subagent" if "subagent" in f"{source}{tsource}".lower() else "main"
        yield Use("codex", model, cwd or "", float(when), tid, role, origin or "")

    rows = db.execute(f"select {', '.join(pick)} from threads where updated_at >= ?", (int(since),)).fetchall()
    return _each(rows, one), "; ".join(f"{n} threads {what}" for what, n in sorted(empty.items()))


def _codex_rollout_model(path: str, full: bool) -> str:
    """The last model in a session log, for rows whose model column is empty."""
    model = ""
    if path and os.path.isfile(path):
        for line in _sampled_lines(Path(path), full):
            if b'"turn_context"' in line:
                model = (_json(line).get("payload") or {}).get("model") or model
    return model


def read_hermes(since: float, full: bool):
    root = _env_dir("HERMES_HOME", ".hermes")
    stores = [p for p in [root / "state.db", *root.glob("profiles/*/state.db")] if p.is_file()]
    if not stores:
        return None
    uses, homeless = [], 0
    for store in stores:
        db = _sqlite(store)
        have = _columns(db, "sessions")
        when = "coalesce(last_activity_at, started_at)" if "last_activity_at" in have else "started_at"
        cwd = "coalesce(cwd, git_repo_root, '')" if {"cwd", "git_repo_root"} <= have else "''"
        for sid, model, folder, last, parent in db.execute(
                f"select id, model, {cwd}, {when}, parent_session_id from sessions where {when} >= ?", (since,)):
            homeless += not folder
            uses.append(Use("hermes", model or "", folder, last, sid, "subagent" if parent else "main"))
    return uses, f"{homeless} sessions record no folder and cannot be tied to a project" if homeless else ""


def read_grok(since: float, full: bool):
    root = _env_dir("GROK_HOME", ".grok") / "sessions"
    if not root.is_dir():
        return None

    def one(path: Path):
        row = _json(path.read_text(encoding="utf-8", errors="replace"))
        when = _epoch(row.get("last_active_at") or row.get("updated_at"))
        if when >= since:
            cwd = (row.get("info") or {}).get("cwd") or unquote(path.relative_to(root).parts[0])
            role = "subagent" if "subagent" in str(row.get("session_kind", "")).lower() else "main"
            yield Use("grok", row.get("current_model_id") or "", cwd, when, path.parent.name, role)

    return _each(root.rglob("summary.json"), one), ""


def read_kimi(since: float, full: bool):
    root = _env_dir("KIMI_CODE_HOME", ".kimi-code") / "sessions"
    if not root.is_dir():
        return None

    def one(wire: Path):
        session = wire.parents[2]
        cwd = _json((session / "state.json").read_text(encoding="utf-8", errors="replace")).get("workDir") or ""
        seen: Dict[str, float] = {}
        for line in _sampled_lines(wire, full):
            if b'"llm.request"' not in line and b'"usage.record"' not in line:
                continue
            row = _json(line)
            when = _epoch(row.get("time"))
            if row.get("type") in ("llm.request", "usage.record") and when >= since:
                model = row.get("modelAlias") or row.get("model") or ""
                seen[model] = max(when, seen.get(model, 0))
        role = "main" if wire.parent.name == "main" else "subagent"
        return [Use("kimi", m, cwd, w, session.name, role) for m, w in seen.items()]

    return _each(_changed_since(root.glob("*/*/agents/*/wire.jsonl"), since), one), ""


def read_kent(since: float, full: bool):
    store = _env_dir("KENT_PERSISTENCE_ROOT", ".kent") / "db" / "main.sqlite3"
    if not store.is_file():
        return None
    db = _sqlite(store)
    uses, unlocked = [], 0
    for sid, category, when, locked, meta, workspace, worktree in db.execute(
            "select s.id, s.category, s.updated_at_unix_ms, s.locked_json, s.metadata_json,"
            " w.canonical_root_path, t.canonical_root_path from sessions s"
            " left join workspaces w on w.id = s.workspace_id"
            " left join worktrees t on t.id = s.worktree_id"
            " where s.updated_at_unix_ms >= ?", (int(since * 1000),)):
        model = _json(locked).get("model") or ""
        unlocked += not model
        cwd = workspace or worktree or _json(meta).get("workspace_root") or ""
        uses.append(Use("kent", model, cwd, _epoch(when), sid, category or "main"))
    return uses, f"{unlocked} sessions never locked a model" if unlocked else ""


def _cursor_support() -> Path:
    for base in (HOME / "Library/Application Support", _env_dir("XDG_CONFIG_HOME", ".config"),
                 Path(os.environ.get("APPDATA") or HOME / "AppData/Roaming")):
        if (base / "Cursor/User").is_dir():
            return base / "Cursor/User"
    return HOME / "Library/Application Support/Cursor/User"


def read_cursor(since: float, full: bool):
    chats, ide = HOME / ".cursor/chats", _cursor_support()
    store = ide / "globalStorage/state.vscdb"
    if not chats.is_dir() and not store.is_file():
        return None

    def chat(meta: Path):   # cursor-agent CLI: folder and time in meta.json, model in the chat's own store
        row = _json(meta.read_text(encoding="utf-8", errors="replace"))
        when = _epoch(row.get("updatedAtMs") or row.get("createdAtMs"))
        if when >= since:
            packed = _sqlite(meta.parent / "store.db").execute("select value from meta where key='0'").fetchone()
            model = _json(bytes.fromhex(packed[0])).get("lastUsedModel") or "" if packed else ""
            yield Use("cursor", model, row.get("cwd") or "", when, meta.parent.name, "main")

    uses = _each(chats.glob("*/*/meta.json"), chat) if chats.is_dir() else []
    # Cursor IDE: one indexed range of the shared key-value store.
    if store.is_file():
        folders = {}
        for info in ide.glob("workspaceStorage/*/workspace.json"):
            uri = _json(info.read_text(encoding="utf-8", errors="replace")).get("folder") or ""
            folders[info.parent.name] = unquote(urlparse(uri).path) if uri.startswith("file:") else ""
        db = _sqlite(store)
        for cid, model, updated, workspace, parent in db.execute(
                "select substr(key, 14), json_extract(value,'$.modelConfig.modelName'),"
                " coalesce(json_extract(value,'$.lastUpdatedAt'), json_extract(value,'$.createdAt')),"
                " json_extract(value,'$.workspaceIdentifier.id'),"
                " json_extract(value,'$.isBestOfNSubcomposer') from cursorDiskKV"
                " where key >= 'composerData:' and key < 'composerData;' and json_valid(value)"):
            when = _epoch(updated)
            if when >= since:
                uses.append(Use("cursor", model or "", folders.get(workspace, ""), when, cid,
                                "subagent" if parent else "main"))
    return uses, ""


def read_pi_family(since: float, full: bool):
    """Pi and the hosts built on it (OmO, Senpi) share one session format."""
    roots = [HOME / f"{name}/agent/sessions" for name in (".pi", ".omo", ".senpi")]
    roots = [r for r in roots if r.is_dir()]
    if not roots:
        return None

    def one(path: Path):
        cwd, seen = "", {}
        for line in _sampled_lines(path, full):
            row = _json(line)
            if row.get("type") == "session":
                cwd = row.get("cwd") or cwd
            message = row.get("message") if row.get("type") == "message" else None
            if isinstance(message, dict) and message.get("role") == "assistant" and message.get("model"):
                seen[message["model"]] = max(_epoch(row.get("timestamp")), seen.get(message["model"], 0))
        return [Use("pi", m, cwd, w, path.stem, "main") for m, w in seen.items() if w >= since]

    return _each(_changed_since((p for r in roots for p in r.rglob("*.jsonl")), since), one), ""


READERS = {
    "claude-code": read_claude_code,
    "codex": read_codex,
    "cursor": read_cursor,
    "grok": read_grok,
    "hermes": read_hermes,
    "kent": read_kent,
    "kimi": read_kimi,
    "pi": read_pi_family,
}


# Stores that are known but that no reader covers: scan and plan have to say so where one exists.
NO_READER = {
    "cline": ".cline",
    "copilot": ".copilot/session-state",
    "gemini-cli": ".gemini/tmp",
    "opencode": ".local/share/opencode",
}


# --- folders to projects -----------------------------------------------------

TEMP_ROOTS = ("/tmp/", "/private/tmp/", "/private/var/", "/var/", f"{tempfile.gettempdir()}/")
TEMP_FOLDERS = ("/scratch-workspaces/",)


def _git(folder: Path, *args: str) -> str:
    try:
        run = subprocess.run(["git", "-C", str(folder), *args], capture_output=True, text=True)
    except FileNotFoundError:
        raise SystemExit("git is needed to tell projects apart and was not found")
    return run.stdout.strip() if run.returncode == 0 else ""


def toplevel(folder: str) -> str:
    """The checkout a folder is in, or the folder itself outside git."""
    top = _git(Path(folder), "rev-parse", "--show-toplevel") if os.path.isdir(folder) else ""
    return top if top and Path(top) != HOME else folder


def git_folder(path: Path) -> bool:
    """True for a bare repository or the folder around one: nothing is checked out there."""
    return bool(_git(path, "rev-parse", "--git-common-dir")) and not _git(path, "rev-parse", "--show-toplevel")


def _temporary(path: Path) -> bool:
    return f"{path}/".startswith(TEMP_ROOTS) or any(name in f"{path}/" for name in TEMP_FOLDERS)


def _origin_key(url: str) -> str:
    """host/owner/repo for any spelling of a git remote."""
    url = re.sub(r"^(\w+://)?([^@/]+@)?", "", url.strip().lower()).rstrip("/")
    return re.sub(r"\.git$", "", re.sub(r":(\d+/)?", "/", url, count=1))


def _main_checkout(here: Path) -> str:
    """The checkout that stands for a folder's repository; "" when it only has a bare one.

    Git lists the main checkout first. A bare repository has none, so the
    worktree on its default branch stands for it, or else the first one.
    """
    entries = [e.splitlines() for e in _git(here, "worktree", "list", "--porcelain").split("\n\n") if e]
    trees = [e for e in entries if "bare" not in e[1:]]
    if len(trees) < len(entries):
        default = _git(Path(entries[0][0].partition(" ")[2]), "symbolic-ref", "HEAD")
        trees.sort(key=lambda e: f"branch {default}" not in e)
    return trees[0][0].partition(" ")[2] if trees else ""


class Projects:
    """Maps a session folder to the main checkout it belongs to."""

    def __init__(self):
        self._seen: Dict[str, tuple] = {}
        self.origins: Dict[str, str] = {}

    def resolve(self, cwd: str) -> tuple:
        """(project path or "", kind): repo, folder, temporary, home, missing, unrecorded."""
        if not cwd:
            return "", "unrecorded"
        if cwd not in self._seen:
            self._seen[cwd] = self._resolve(cwd)
        return self._seen[cwd]

    def _resolve(self, cwd: str) -> tuple:
        path = Path(cwd).expanduser()
        if not path.is_absolute():      # a folder of another system, or a name without its place
            return cwd, "missing"
        here = path
        while not os.path.isdir(here) and here != here.parent:
            here = here.parent      # a removed worktree inside a repository still names it
        if _git(here, "rev-parse", "--git-common-dir"):
            checkout = _main_checkout(here)     # a worktree belongs to its main checkout
            if not checkout:
                return str(path), "folder"
            top = Path(checkout)
            if top != HOME:
                origin = _git(top, "config", "--get", "remote.origin.url")
                if origin and not _temporary(top):
                    self.origins.setdefault(_origin_key(origin), str(top))
                return str(top), "temporary" if _temporary(top) else "repo"
        if _temporary(path):
            return str(path), "temporary"
        if path == HOME:
            return str(path), "home"
        return (str(path), "folder") if os.path.isdir(path) else (str(path), "missing")

    def by_origin(self, url: str) -> str:
        return self.origins.get(_origin_key(url), "") if url else ""


# --- report ------------------------------------------------------------------

def scan(days: int = 30, hosts: Optional[List[str]] = None, full: bool = False,
         only: Optional[List[str]] = None) -> dict:
    """The usage report. `only` limits it to the projects that hold these folders."""
    since = time.time() - days * 86400
    report_hosts, uses = {}, []
    for name, reader in READERS.items():
        if hosts and name not in hosts:
            continue
        seen_by_reader.clear()
        try:
            result = reader(since, full)
        except Exception as error:      # one unreadable host must not hide the others
            # Only the kind of error: a database error can quote the stored text.
            report_hosts[name] = HostReport(status="error", note=f"the store could not be read ({type(error).__name__})")
            continue
        if result is None:
            report_hosts[name] = HostReport(status="absent", note="no session store found")
            continue
        found, note = result
        note = "; ".join(filter(None, [
            note,
            f"{seen_by_reader['sampled']} large logs were sampled; --full reads every line" if seen_by_reader["sampled"] else "",
            f"{seen_by_reader['damaged']} records could not be read" if seen_by_reader["damaged"] else "",
            "a store was locked, so its newest sessions may be missing" if seen_by_reader["locked"] else ""]))
        named = [u for u in found if u.model.strip().lower() not in NOT_MODELS]
        report_hosts[name] = HostReport(status="ok", sessions=len({u.session for u in named}), note=note)
        uses += named
    for name, folder in NO_READER.items():
        if (HOME / folder).is_dir() and (not hosts or name in hosts):
            report_hosts[name] = HostReport(status="error", note="it was used on this machine, but there is no reader for it yet, so its models are not counted")

    projects = Projects()
    # First, so that the named projects' remotes are known when deleted worktrees are placed.
    wanted = None if only is None else {projects.resolve(str(Path(p).expanduser().resolve()))[0] for p in only}
    placed = [(use, *projects.resolve(use.cwd)) for use in uses]
    groups: Dict[tuple, Dict[tuple, dict]] = defaultdict(dict)
    for use, path, kind in placed:
        if projects.by_origin(use.origin) and (kind == "missing" or kind == "temporary" and not os.path.isdir(use.cwd)):
            path, kind = projects.by_origin(use.origin), "repo"
        entry = groups[(path, kind)].setdefault(
            (use.host, use.model), {"main": set(), "subagent": set(), "last": 0.0})
        entry["main" if use.role == "main" else "subagent"].add(use.session)
        entry["last"] = max(entry["last"], use.when)

    out = []
    for (path, kind), models in groups.items():
        if wanted is not None and path not in wanted:
            continue
        rows = [{"host": h, "model": m, "sessions": len(e["main"]), "subagent_sessions": len(e["subagent"]),
                 "last_used": _day(e["last"])} for (h, m), e in models.items()]
        rows.sort(key=lambda r: (-r["sessions"], -r["subagent_sessions"], r["model"]))
        out.append({"path": path, "kind": kind, "models": rows})
    out.sort(key=lambda p: (p["kind"] != "repo", -sum(r["sessions"] for r in p["models"]), p["path"]))
    if wanted is not None:              # a project nobody used yet still gets an answer
        out += [{"path": p, "kind": "unused", "models": []} for p in sorted(wanted - {o["path"] for o in out})]

    totals: Dict[str, dict] = {}
    for use in uses:
        entry = totals.setdefault(use.model, {"hosts": set(), "main": set(), "subagent": set(), "last": 0.0})
        entry["hosts"].add(use.host)
        entry["main" if use.role == "main" else "subagent"].add(use.session)
        entry["last"] = max(entry["last"], use.when)
    models = [{"model": m, "hosts": sorted(e["hosts"]), "sessions": len(e["main"]),
               "subagent_sessions": len(e["subagent"]), "last_used": _day(e["last"])} for m, e in totals.items()]
    models.sort(key=lambda r: (-r["sessions"], -r["subagent_sessions"], r["model"]))
    return {"days": days, "since": _day(since), "hosts": report_hosts, "models": models, "projects": out}


def _day(epoch: float) -> str:
    return datetime.fromtimestamp(epoch, timezone.utc).strftime("%Y-%m-%d") if epoch else ""
