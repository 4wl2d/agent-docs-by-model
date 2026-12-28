# Hosts

What each agent host loads, where the installer puts things for it, and where its threads are. Checked 2026-12-26 against the documentation, the public source or a local installation; sources are in [evidence.md](evidence.md). The machine-readable part is `HOSTS` in [`tools/sync.py`](../tools/sync.py) and `READERS` in [`tools/scan.py`](../tools/scan.py).

## Where things go

| Host | Project docs it loads | Model notes reach it through | Skills go to |
|---|---|---|---|
| `claude-code` | `CLAUDE.md` in the folder and above, with imports. `AGENTS.md` alone only if there is no `CLAUDE.md` [[F07]](evidence.md#standards-and-studies) | the marked block in `CLAUDE.md` | `.claude/skills/` |
| `codex` | `AGENTS.md` from the repository root down to the folder, 32 KiB in all [[oai-06]](evidence.md#gpt-models-and-codex) | `notes.py` | `.agents/skills/` |
| `cursor` | `AGENTS.md`, also nested; `.cursor/rules/*.mdc` [[H19, H20]](evidence.md#hosts) | `notes.py` | `.agents/skills/` |
| `grok` | every `AGENTS.md` and `CLAUDE.md` on the path, `.grok/rules/*.md`; in a trusted folder only [[GK-01, GK-09]](evidence.md#grok-and-kimi) | `.grok/rules/model-notes.md` | `.agents/skills/`, which it prefers to `.claude/skills/` |
| `hermes` | one kind only, first found: `.hermes.md`, `AGENTS.override.md`, `AGENTS.md`, `CLAUDE.md`, `.cursorrules`. `AGENTS.md` files are merged from the repository root down [[H07, H10]](evidence.md#hosts) | `notes.py` | `.agents/skills/` (after `hermes skills trust`) |
| `kent` | the root `AGENTS.md` only [[H14, H15]](evidence.md#hosts) | `notes.py` | `.kent/skills/` |
| `kimi` | `.kimi-code/AGENTS.md` and `AGENTS.md` on the path; never `CLAUDE.md` [[KM-06, KM-10]](evidence.md#grok-and-kimi) | `.kimi-code/AGENTS.md` | `.agents/skills/` |
| `opencode` | `AGENTS.md`; `CLAUDE.md` only where there is no `AGENTS.md` [[H22, H25]](evidence.md#hosts) | `notes.py` | `.agents/skills/` |
| `pi` (also OmO and Senpi) | `AGENTS.md`, or `CLAUDE.md` where there is none [[H33]](evidence.md#hosts) | `notes.py` | `.agents/skills/` |

No host chooses a doc or a skill by model [[H01]](evidence.md#hosts). That is why the model notes exist as separate files, and why a skill whose readers are of several grades has a short `SKILL.md` that sends each model to its version.

## notes.py

Of the five hosts checked, only Claude Code tells the model its exact id [[H31]](evidence.md#hosts). Grok Build names the model where its own list has a label ("Grok 4.6"), otherwise only "Grok". Codex says "based on GPT-6" without the tier. In Kimi and Kent no statement was found. A line such as "if you are Luna, read this" therefore fails in most hosts.

The hosts do export the id of the session to the commands an agent runs. `.agents/tools/notes.py` uses it to look up the model in the host's own store, and prints the notes for that model. `AGENTS.md` asks the agent to run it once. If the lookup fails, the script uses the variant that this host uses most. `cursor`, `opencode` and `pi` have no lookup yet; without any session id the script assumes one of these and uses the most explicit variant installed for them, and `--model ID` names the model directly.

A subagent sees the session id of its parent, so the lookup finds the parent's model. If one host was started from another host's shell, both ids are set; the script then takes the host whose process is nearest. In both cases `--model ID` is certain, and the `SKILL.md` that sends each model to its version asks for it.

| Host | Variable | Lookup |
|---|---|---|
| `codex` | `CODEX_THREAD_ID` | the last turn in the session log, else `threads.model` in `~/.codex/state_N.sqlite` |
| `kent` | `KENT_SESSION_ID` | `sessions.locked_json` in `~/.kent/db/main.sqlite3` |
| `grok` | `GROK_SESSION_ID` | `summary.json` of the session |
| `kimi` | `KIMI_SESSION_ID` | the last request in `wire.jsonl` |
| `hermes` | `HERMES_SESSION_ID` | `sessions.model` in `~/.hermes/state.db` |
| `claude-code` | `CLAUDE_CODE_SESSION_ID` | the last reply in the transcript; the model can also pass `--model` |

### Loading the notes without a command

Hooks can load the notes with no action by the model, in the hosts that tell a hook which model runs [[H02, H30]](evidence.md#hosts). The command is the same everywhere:

```
python3 .agents/tools/notes.py --hook
```

| Host | File | Events that carry the model |
|---|---|---|
| `claude-code` | `.claude/settings.json` | `SessionStart`, `PostModelSwitch`. Not `SubagentStart`: a subagent knows its id and follows the list in `CLAUDE.md` |
| `codex` | `.codex/hooks.json` | `SessionStart`, `SubagentStart` |

The installer does not add hooks, because a hook is code that runs by itself in every session. Codex also asks you to review and trust the hook before it runs [[oai-32]](evidence.md#gpt-models-and-codex).

## Writing in a sandbox

Codex's default sandbox makes `.git`, `.codex` and `.agents/` read-only inside a project it may otherwise edit, and refuses to create `.agents/` where there is none [[oai-31]](evidence.md#gpt-models-and-codex). `notes.py` only reads and works there. `install`, `sync.py` and every edit of a file in `.agents/` need the user's approval to run outside the sandbox. The tools say so when a write is refused.

To avoid an approval for each step, the user can create the folder and name it as a writable root when starting Codex for a rollout [[oai-31]](evidence.md#gpt-models-and-codex):

```
mkdir -p .agents && codex --add-dir "$PWD/.agents"
```

The sandbox also has no network access by default [[oai-32]](evidence.md#gpt-models-and-codex). Cloning this repository then needs an approval, or a checkout that is already on the machine.

## Where threads are

`scan` reads these. It takes the model, the folder and the time, and no conversation text. The table comes from looking at local installations and the hosts' public source on 2026-12-26 [[H32]](evidence.md#hosts); a host can change its store at any time, and `scan` then reports that host as unreadable or empty.

| Host | Store | Model | Folder |
|---|---|---|---|
| `claude-code` | `~/.claude/projects/**/*.jsonl` | `message.model` on replies | `cwd` |
| `codex` | `~/.codex/state_*.sqlite`, table `threads` | `model` | `cwd`, `git_origin_url` |
| `cursor` | `~/.cursor/chats/*/*/`; the editor's `state.vscdb` | `lastUsedModel`; `modelConfig.modelName` | `cwd`; the workspace |
| `grok` | `~/.grok/sessions/**/summary.json` | `current_model_id` | `info.cwd` |
| `hermes` | `~/.hermes/state.db`, table `sessions` | `model` | `cwd`, usually empty |
| `kent` | `~/.kent/db/main.sqlite3`, table `sessions` | `locked_json.model` | the workspace or worktree |
| `kimi` | `~/.kimi-code/sessions/*/*/agents/*/wire.jsonl` | `modelAlias` | `workDir` in `state.json` |
| `pi` | `~/.pi`, `~/.omo`, `~/.senpi`: `agent/sessions/**/*.jsonl` | `message.model` | `cwd` in the first line |

Known gaps:

- OpenCode, Gemini CLI, Copilot and Cline have no reader yet. Their sessions are not counted. If one of them has its usual folder in the home folder, `plan` prints `could not be read` with the reason, and `scan` prints `error`. Name the models of OpenCode with `--variant opencode=VARIANT`, which leaves the other hosts as they are. The other three are not hosts that `install` knows.
- Codex stores one model per thread, the latest. Earlier models of a thread that switched are not counted. Rows without a model are threads that never ran a turn.
- Logs over 2.5 MB (Claude Code, Codex, Kimi, Pi) are read at ten evenly spread places, and `scan` says how many. On 60 large Claude transcripts (up to 60 MB) this found the same models as reading every line. A model that wrote a single reply can be missed. `--full` reads everything.
- Damaged records are left out and counted in the line of their host.
- Hermes sessions without a folder count for the machine, not for a project.
- A folder that no longer exists is matched to a repository through its git remote (Codex) or the nearest folder that still exists.
- In a bare repository with worktrees, the worktree on the default branch stands for all of them.

## Local models

A setting of the server can cost more than any text can repair:

- Ollama gives a window of 32K at 24 to 48 GiB of video memory and recommends at least 64,000 tokens for agents [[LM-27]](evidence.md#local-and-open-weight-models). Check this first.
- Meta's launcher starts OpenCode and Hermes at low effort, although the model card recommends high or xhigh for coding [[LM-07]](evidence.md#local-and-open-weight-models).
- The template that comes with Qwen3.8-27B rejects developer messages and the effort name "high" [[LM-11]](evidence.md#local-and-open-weight-models). Kent sends `AGENTS.md` as a developer message [[H14]](evidence.md#hosts), so it needs a template that accepts them (inference).

## Names that collide

If two folders hold a skill with the same name, hosts disagree: Claude Code prefers the personal one, Hermes and Gemini CLI the project's, and Codex and Kent list both [[A27]](evidence.md#claude-models) [[F05]](evidence.md#standards-and-studies) [[H10, H15, H27]](evidence.md#hosts). Cursor reads `.agents/skills/`, `.claude/skills/` and `.codex/skills/` and documents no order [[H20]](evidence.md#hosts), so when Cursor is in use the installer writes the same text to every folder.

## Add a host

1. Find where it stores sessions. Read the structure only: which field holds the model, the folder and the time.
2. Write a reader in `tools/scan.py` that yields `Use` records, and list it in `READERS`.
3. Find which project docs and skill folders it loads, and add it to `HOSTS` in `tools/sync.py`.
4. If it exports a session id, add the lookup to `HOSTS` in `tools/notes.py`.
5. Add a line to the tables above and a case to `tests/test_scan.py`.
