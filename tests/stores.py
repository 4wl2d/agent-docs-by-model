"""Small copies of every host's session store, with invented content."""
import json
import sqlite3
import subprocess
import time
from datetime import datetime, timezone

NOW = time.time()
SECRET = "PRIVATE-PROMPT-TEXT"


def iso(days_ago=0.0):
    return datetime.fromtimestamp(NOW - days_ago * 86400, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def write(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(r, separators=(",", ":")) for r in rows) + "\n")


def database(path, script):
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.executescript(script)
    db.commit()
    db.close()


def repo(path, origin=""):
    path.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-q", str(path)], check=True)
    if origin:
        subprocess.run(["git", "-C", str(path), "remote", "add", "origin", origin], check=True)
    return path


def claude_line(model, cwd, days_ago=0.0, text=SECRET, **extra):
    return {"type": "assistant", "timestamp": iso(days_ago), "cwd": str(cwd),
            "message": {"model": model, "content": text}, **extra}


def build(home, app, other):
    """One or two sessions per host. `app` and `other` are project folders."""
    claude = home / ".claude/projects/app"
    write(claude / "c1.jsonl", [{"type": "user", "cwd": str(app), "message": {"content": SECRET}},
                               claude_line("claude-opus-5-6", app / "src"), claude_line("<synthetic>", app)])
    write(claude / "c2.jsonl", [claude_line("claude-opus-5-6", app, 2)])
    write(claude / "old.jsonl", [claude_line("claude-opus-5-5", app, 90)])
    write(claude / "c1/subagents/agent-1.jsonl", [claude_line("claude-haiku-5-5", app)])

    now = int(NOW)
    gone = "/nowhere/worktrees/other"
    write(home / ".codex/sessions/2026/12/26/rollout-x-t3.jsonl",
          [{"type": "turn_context", "payload": {"model": "gpt-6-luna", "text": SECRET}}])
    database(home / ".codex/state_5.sqlite", f"""
        create table threads (id, model, cwd, updated_at, source, thread_source, git_origin_url, rollout_path, tokens_used);
        insert into threads values ('t1', 'gpt-6.3-astra', '{app}', {now}, 'cli', 'user', '', '', 10);
        insert into threads values ('t2', 'gpt-6.3-astra', '{gone}', {now}, 'cli', 'user', 'git@example.com:team/other.git', '', 10);
        insert into threads values ('t3', null, '{app}', {now}, 'cli', 'user', '',
            '{home}/.codex/sessions/2026/12/26/rollout-x-t3.jsonl', 10);
        insert into threads values ('t4', null, '{app}', {now}, 'cli', 'user', '', '', 0);
        insert into threads values ('t5', 'gpt-6.2-sol', '{app}', {now}, '{{"subagent":"review"}}', 'subagent', '', '', 5);""")

    database(home / ".hermes/state.db", f"""
        create table sessions (id, model, cwd, git_repo_root, started_at, last_activity_at, parent_session_id);
        insert into sessions values ('h1', 'muse-glimmer-1.5', '{other}', null, {now}, {now}, null);
        insert into sessions values ('h2', 'muse-glimmer-1.5', null, null, {now}, {now}, 'h1');""")

    write(home / ".grok/sessions/app/g1/summary.json",
          [{"info": {"cwd": str(app)}, "current_model_id": "grok-4.7", "last_active_at": iso(1), "title": SECRET}])

    kimi = home / ".kimi-code/sessions/wd_app/session_k1"
    write(kimi / "state.json", [{"workDir": str(other)}])
    write(kimi / "agents/main/wire.jsonl", [{"type": "llm.request", "time": now * 1000, "modelAlias": "kimi-code/k3"}])

    database(home / ".kent/db/main.sqlite3", f"""
        create table workspaces (id, canonical_root_path);
        create table worktrees (id, canonical_root_path);
        create table sessions (id, category, updated_at_unix_ms, locked_json, metadata_json, workspace_id, worktree_id);
        insert into workspaces values ('w1', '{app}');
        insert into sessions values ('e1', 'main', {now * 1000}, '{{"model":"gpt-6.3-astra","key":"{SECRET}"}}', '{{}}', 'w1', null);
        insert into sessions values ('e2', 'subagent', {now * 1000}, null, '{{}}', 'w1', null);""")

    chat = home / ".cursor/chats/hash/u1"
    write(chat / "meta.json", [{"cwd": str(other), "updatedAtMs": now * 1000}])
    packed = json.dumps({"lastUsedModel": "cursor-grok-4.6-xhigh-fast", "key": SECRET}).encode().hex()
    database(chat / "store.db", f"create table meta (key, value); insert into meta values ('0', '{packed}');")
    ide = home / "Library/Application Support/Cursor/User"
    write(ide / "workspaceStorage/ws1/workspace.json", [{"folder": other.as_uri()}])
    composer = json.dumps({"modelConfig": {"modelName": "claude-sonnet-5-6"}, "lastUpdatedAt": now * 1000,
                           "workspaceIdentifier": {"id": "ws1"}, "text": SECRET})
    database(ide / "globalStorage/state.vscdb", f"""
        create table cursorDiskKV (key text primary key, value);
        insert into cursorDiskKV values ('composerData:z1', '{composer}');
        insert into cursorDiskKV values ('bubbleId:z1', '{SECRET}');""")

    write(home / ".pi/agent/sessions/app/p1.jsonl",
          [{"type": "session", "cwd": str(app)},
           {"type": "message", "timestamp": iso(), "message": {"role": "assistant", "model": "qwen3.8-27b", "content": SECRET}}])
