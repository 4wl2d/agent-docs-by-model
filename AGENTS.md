# Agent docs by model

Formats, templates and skills for writing project docs and skills that AI coding agents read, graded by how much the reading model works out by itself.

## Start here

1. Run `python3 tools/agent_docs.py which`. If your system prompt names your exact model id, add `--model ID`. It prints the skill files written for you, and how you work best.
2. Match the request:

| The request | Do this |
|---|---|
| Install or update docs and skills in projects; look at recent threads; find the models used | Follow your version of `skills/roll-out-agent-docs/` |
| Write or change one project's agent docs | Follow your version of `skills/write-agent-docs/` |
| Write or convert a skill | Follow your version of `skills/write-agent-skill/` |
| Place a new model, or change the text for one | Read `docs/grades.md`, then "Change this repository" |
| Change this repository | Read on |

Read only your own version.

If the request came with this repository but is about another folder, that folder is the project. This repository is then only the source; do not change it.

## Ask first

- Ask before pushing or opening a pull request here, unless the user asked for it; the repository is public.

## Commands

- Quick check: `python3 tools/validate.py`. Passes when it prints `0 error(s), 0 warning(s)`.
- Full check: `python3 tools/validate.py && python3 -m unittest discover -s tests` (about 25 seconds). Passes when it ends with `OK`.

## Rules

- A change to what a skill achieves starts in its `outcome.md` and then goes into every version, because the versions may differ only in how much they settle for the reader.
- Every factual claim about a model or host in `format/`, `registry/` and `docs/` cites an id from `docs/evidence.md`, because outdated claims have to be found again when a model changes. An entry that nothing cites any more is deleted.
- Only the models that `docs/grades.md` names get a line of their own. Every other model is placed in a grade, because each text for one model has to be kept true.
- Edit `tools/notes.py`, `tools/sync.py` and `tools/check.py` with care: they are copied into projects and must run alone, on Python 3.9, without packages.
- No personal paths, project names or scan output in the repository, because it is public.

## Where to look

- The format of docs: `format/docs.md`
- The format of skills: `format/skills.md`
- Why each grade exists, the rules for `format/notes/`, and probes for a new model: `docs/grades.md`
- What a host loads and where its threads are: `docs/hosts.md`

## Done

- The full check passes.
