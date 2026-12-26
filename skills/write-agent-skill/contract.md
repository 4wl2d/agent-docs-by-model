# Contract: write-agent-skill

**Outcome.** One skill exists in `.agents/skill-sources/<skill>/` with a contract and a version for each model used in the project, the host folders are regenerated, and the check passes. Or the skill was not justified, and the smaller thing that fits was made instead.

**Use when** a procedure should become a skill, an existing skill has to work for more models, or a skill has to change.

**Not when** one rule or one command is enough (`write-agent-docs`).

## Must hold

1. **The format has to be installed.** If the project has no `.agents/agent-docs.json`, install it first from a checkout of `https://github.com/4wl2d/agent-docs-by-model` (called `REPO`): `python3 REPO/tools/agent_docs.py install --project PATH`. If it finds no sessions to choose from, add `--variant HOST=VARIANT` for the running model and the others the user names; `which --model ID` prints the variant. If the user wants only the skill and no install, use the same files from `REPO` (`format/`, `variants/<variant>/`) and leave out the two project scripts; the finished `SKILL.md`, with its scripts and references next to it, then goes into the folder that its host reads (`REPO/docs/hosts.md`). If several models read one folder, the version for the least capable of them goes there. The contract stays out of the host folders and goes into the answer.
2. **Read first.** `.agents/format/skills.md`, and `.agents/format/<variant>/guide.md` with the `SKILL.md` template next to it for each version to be written. The variants in use are listed in `.agents/agent-docs.json`.
3. **Decide if a new skill is justified** by the three conditions in `format/skills.md`. If not, say which smaller form fits and make that. An existing skill that the user wants to keep is converted in any case; if it fails a condition, the report says so.
4. **Contract before versions.** Write or change `contract.md` first. Every version then reaches the same outcome with the same limits and facts.
5. **Name.** A verb and an object, unique among project and personal skills. An existing skill keeps its name; the report says if the name breaks this rule.
6. **Converting an existing skill.** Its behaviour, limits, frontmatter fields, scripts and references carry over. A field that is a limit, such as `disable-model-invocation`, stays or becomes a sentence in every version, as `format/skills.md` says. Copy the files; only `scripts/`, `references/`, `assets/` and `agents/` reach the hosts, so other files go into one of them. If a host's skill folder is only a link to the skill being converted, the link goes together with the old folder, unless its own host is not in `.agents/agent-docs.json`. Such a link stays; if it leads nowhere afterwards, it is pointed to the generated folder; `check.py` names such a link and prints the command. A folder behind a link to a place outside the project, or one that a plugin, submodule or lock file names, belongs to something else: leave it and report it. Paths in the text follow the files that moved. An old folder whose host is not in `.agents/agent-docs.json` (`plan` says that the folder or link stays) is kept and reported, because nothing writes the skill there again; the skill is converted for the other hosts all the same. Compare any other old folder with the sources, delete it, then run `sync.py`, which does not overwrite a file it did not write. Delete it only if git holds it unchanged, a copy exists, or the user agrees.
7. **Evidence.** Run each command in the skill once, or mark it "not run". Do not run a slow, paid or destructive command just to check it. Put a fixed series of commands in a script and run the script.
8. **Do not edit generated folders.** They are listed under `generated` in `.agents/agent-docs.json`.
9. **A version for another model** is written with that model's guide, not with your own preferences. A model that should not run the skill gets a line ``No version for `variant`: reason`` in the contract.
10. **A refused write is not worked around.** Codex's default sandbox makes `.agents/` read-only; ask for approval to run the step outside the sandbox.
11. **The skill is named in `AGENTS.md`**, under `Where to look`, with the condition for using it, because Codex shows a model only the names of skills. If there is no `AGENTS.md`, the line goes into the report.
12. **After a fresh install** the docs still have unfilled slots, and `check.py` reports them. Fill them as `write-agent-docs` says. A version for a light or local model may leave them and report them as open.

## Check

`python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py` ends with `0 error(s)`. Then use the skill once on a real case, or say that it was not tried.

## Report

The skill's name and purpose, the versions written, what was run, what was not tried and with which models.

## Tried with

See "Tried here" in `docs/evidence.md` of the repository. Versions not named there are untested.

## Required text

- contains: `.agents/format/skills.md`
- contains: `guide.md`
- contains: `.agents/skill-sources/`
- contains: `contract.md`
- contains: `python3 .agents/tools/sync.py`
- contains: `python3 .agents/tools/check.py`
- contains: `.agents/agent-docs.json`
- contains: `tools/agent_docs.py install`
