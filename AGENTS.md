# Agent docs by model

Formats, templates and skills for writing project docs and skills that AI coding agents read, with a version per model.

## Start here

1. Find your version: `python3 tools/agent_docs.py which`. If your system prompt names your exact model id, add `--model ID`. It prints the skill files written for you.
2. Match the request:

| The request | Do this |
|---|---|
| Install or update docs and skills in projects; look at recent threads; find the models used | Follow your version of `skills/roll-out-agent-docs/` |
| Write or change one project's agent docs | Follow your version of `skills/write-agent-docs/` |
| Write or convert a skill | Follow your version of `skills/write-agent-skill/` |
| Cover a new model | Follow your version of `skills/add-model-variant/` |
| Change this repository | Read on |

Read only your own version. The `contract.md` next to it is for authors.

If the request came with this repository but is about another folder, that folder is the project. This repository is then only the source; do not change it.

## Ask first

- Ask before pushing or opening a pull request here, unless the user asked for it; the repository is public.

## Commands

- Check the repository: `python3 tools/validate.py`
- Run the tests: `python3 -m unittest discover -s tests` (about ten seconds)

## Rules

- A change to what a skill achieves starts in its `contract.md` and then goes into every version, because the versions may differ only in form.
- Every factual claim about a model or host in `variants/` cites an id from `docs/evidence.md`, because outdated claims have to be found again when a model changes.
- Edit `tools/notes.py`, `tools/sync.py` and `tools/check.py` with care: they are copied into projects and must run alone, on Python 3.9, without packages.
- No personal paths, project names or scan output in the repository, because it is public.

## Where to look

- The format of docs: `format/docs.md`
- The format of skills: `format/skills.md`
- How models are divided, and probes for a new one: `docs/variants.md`
- What a host loads and where its threads are: `docs/hosts.md`

## Done

- `python3 tools/validate.py` prints `0 error(s)` and the tests pass.
