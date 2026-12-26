#!/usr/bin/env python3
"""Print the working notes for the model that is running in this project.

    notes.py                 find the running model and print its notes
    notes.py --name          print only the variant name
    notes.py --model ID      use this model id instead of looking it up
    notes.py --hook          take the model from a hook's JSON on stdin; print nothing without one

The model id comes from the host's own session store, looked up by the session
id the host exports. Only the model field is read. Python 3.9+, no packages.
"""
import argparse
import json
import os
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
EFFORT = r"(?:-(?:thinking|minimal|none|low|medium|high|xhigh|max|ultra|fast|persistent|preview|latest))+$"


def normalise(model: str) -> str:
    """One spelling for the ids different hosts use for the same model."""
    name = model.strip().lower().rsplit("/", 1)[-1]
    name = re.sub(r"\[.*?\]$", "", name)            # claude-opus-5-6[1m]
    name = re.sub(r"^cursor-", "", name)            # cursor-grok-4.6-xhigh-fast
    name = re.sub(r"^(?:[a-z-]+\.)?anthropic\.", "", name)     # us.anthropic.claude-opus-5-6-v1:0
    name = re.sub(r"(?<=\d)-v\d+(:\d+)?$", "", name)
    name = re.sub(r"[-@]20\d{6}$", "", name)        # claude-haiku-4-5-20251001
    return re.sub(EFFORT, "", name) or name


def pick_variant(model: str, variants: dict) -> str:
    """The first variant with a pattern matching the id, else an empty string."""
    name = normalise(model)
    for variant, entry in variants.items():
        if any(re.search(pattern, name) for pattern in entry["models"]):
            return variant
    return ""


def open_modes(store: Path) -> list:
    """SQLite options in the order to try. Opening a store in WAL mode creates
    files next to it, so that is done only when a log holds newer rows. The
    immutable form also works in a read-only sandbox."""
    log = store.with_name(store.name + "-wal")
    live = log.is_file() and log.stat().st_size > 0
    return ["?mode=ro", "?mode=ro&immutable=1"] if live else ["?mode=ro&immutable=1", "?mode=ro"]


def _query(store: Path, sql: str, key: str) -> str:
    if not store.is_file():
        return ""
    for mode in open_modes(store):
        try:
            row = sqlite3.connect(store.resolve().as_uri() + mode, uri=True, timeout=2).execute(sql, (key,)).fetchone()
            return (row[0] or "") if row else ""
        except sqlite3.Error:
            continue
    return ""


def _last_match(path: Path, marker: bytes, fields) -> str:
    """The newest value of the first present field on lines holding the marker."""
    with path.open("rb") as handle:
        size = path.stat().st_size
        for reach in (1 << 18, 1 << 22, size):
            handle.seek(max(0, size - reach))
            for line in reversed(handle.read().split(b"\n")):
                if marker not in line:
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(row, dict) or row.get("isSidechain"):     # a subagent's line
                    continue
                for field in fields:
                    value = row
                    for part in field.split("."):
                        value = value.get(part) if isinstance(value, dict) else None
                    if isinstance(value, str) and value and value != "<synthetic>":
                        return value
            if reach >= size:
                break
    return ""


def _root(var: str, default: str) -> Path:
    return Path(os.environ.get(var) or HOME / default)


def codex_store(root: Path):
    """The newest state_N.sqlite, or None. Backup copies have other names."""
    stores = [(int(m.group(1)), p) for p in root.glob("state_*.sqlite") for m in [re.fullmatch(r"state_(\d+)\.sqlite", p.name)] if m]
    return max(stores)[1] if stores else None


def _codex(session: str) -> str:
    root = _root("CODEX_HOME", ".codex")
    logs = sorted(root.glob(f"sessions/*/*/*/rollout-*{session}.jsonl"))
    model = _last_match(logs[-1], b'"turn_context"', ["payload.model"]) if logs else ""
    store = codex_store(root)
    if not model and store:     # the row is filled in later than the log
        model = _query(store, "select model from threads where id = ?", session)
    return model


def _kent(session: str) -> str:
    return _query(_root("KENT_PERSISTENCE_ROOT", ".kent") / "db/main.sqlite3",
                  "select json_extract(locked_json, '$.model') from sessions where id = ?", session)


def _hermes(session: str) -> str:
    return _query(_root("HERMES_HOME", ".hermes") / "state.db", "select model from sessions where id = ?", session)


def _grok(session: str) -> str:
    for path in _root("GROK_HOME", ".grok").glob(f"sessions/*/{session}/summary.json"):
        return json.loads(path.read_text(encoding="utf-8")).get("current_model_id") or ""
    return ""


def _kimi(session: str) -> str:
    logs = sorted(_root("KIMI_CODE_HOME", ".kimi-code").glob(f"sessions/*/*{session}/agents/main/wire.jsonl"))
    return _last_match(logs[-1], b'"model', ["modelAlias", "model"]) if logs else ""


def _claude(session: str) -> str:
    logs = sorted(_root("CLAUDE_CONFIG_DIR", ".claude").glob(f"projects/*/{session}.jsonl"))
    return _last_match(logs[-1], b'"type":"assistant"', ["message.model"]) if logs else ""


HOSTS = [
    ("kent", "KENT_SESSION_ID", _kent),
    ("codex", "CODEX_THREAD_ID", _codex),
    ("grok", "GROK_SESSION_ID", _grok),
    ("kimi", "KIMI_SESSION_ID", _kimi),
    ("hermes", "HERMES_SESSION_ID", _hermes),
    ("claude-code", "CLAUDE_CODE_SESSION_ID", _claude),
]


def _nearest(hosts: list) -> str:
    """Of several hosts, the one whose process is closest above this one."""
    try:
        rows = subprocess.run(["ps", "-axo", "pid=,ppid=,comm="], capture_output=True, text=True, timeout=5).stdout
    except (OSError, subprocess.SubprocessError):       # a sandbox may refuse it
        return ""
    above = {pid: (parent, name) for pid, parent, name in (r.split(None, 2) for r in rows.splitlines() if len(r.split(None, 2)) == 3)}
    pid = str(os.getppid())
    while pid in above:
        pid, name = above[pid]
        for host in hosts:
            if re.search(rf"\b{host.split('-')[0]}\b", name.rsplit("/", 1)[-1], re.I):
                return host
    return ""


def running_model() -> tuple:
    """(host, model id) of the running session; empty strings when unknown.

    A host started from another host's shell inherits the outer session id, so
    more than one can be set. The nearest process then decides.
    """
    found = {}
    for host, variable, lookup in HOSTS:
        session = os.environ.get(variable)
        if session and re.fullmatch(r"[\w.:-]+", session):
            try:
                found[host] = lookup(session)
            except (OSError, ValueError):
                found[host] = ""
    if not found:
        return "", ""
    host = next(iter(found))
    if len(found) > 1:
        near = _nearest(list(found))
        if not near:
            print(f"notes.py: sessions of several hosts found ({', '.join(found)}), using {host}; "
                  "if your system prompt names your model id, run again with --model ID", file=sys.stderr)
        host = near or host
    return host, found[host]


def guess(host: str, config: dict, model: str = "") -> str:
    """The notes to use when the model id is unknown or has no variant here."""
    here = config["hosts"].get(host, [])
    # A model of the same family is closer than another one in the same host.
    by_need = sorted(config["variants"], key=lambda v: -config["variants"][v]["explicitness"])
    family = [v for v in [*here, *by_need] if re.search(rf"\b{v.split('-')[0]}\b", model, re.I)]
    if family or here:
        return (family or here)[0]
    # No session id at all: it can only be a host that exports none.
    known = {name for name, _, _ in HOSTS}
    silent = [v for name, variants in config["hosts"].items() if name not in known for v in variants]
    return max(silent, key=lambda v: config["variants"][v]["explicitness"]) if silent and not host else config["fallback"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--model", default="")
    parser.add_argument("--name", action="store_true")
    parser.add_argument("--hook", action="store_true")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent       # the .agents folder
    config = json.loads((root / "agent-docs.json").read_text(encoding="utf-8"))
    host, model = "", args.model
    if args.hook:
        try:
            event = json.load(sys.stdin)
        except ValueError:
            event = {}
        model = (event.get("model") or event.get("to_model")) if isinstance(event, dict) else ""
        # say nothing rather than load another model's notes
        if not isinstance(model, str) or not model or not pick_variant(model, config["variants"]):
            return 0
    if not model:
        host, model = running_model()
    elif not pick_variant(model, config["variants"]):
        host = running_model()[0]
    variant = pick_variant(model, config["variants"]) if model else ""
    if not variant:
        variant = guess(host, config, model)
        print(f"notes.py: {'no notes for ' + model if model else 'the running model could not be identified'}; "
              f"using {variant}", file=sys.stderr)
    if args.name:
        print(variant)
        return 0
    path = root / "models" / f"{variant}.md"
    if not path.is_file():
        sys.exit(f"notes.py: {path} is missing" if config.get("scope") != "user" else
                 "notes.py: only --name works for skills installed in the home folder")
    sys.stdout.buffer.write(path.read_bytes())
    return 0


if __name__ == "__main__":
    sys.exit(main())
