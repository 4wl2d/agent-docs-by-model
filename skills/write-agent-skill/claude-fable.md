---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

**Result:** `.agents/skill-sources/<skill>/` holds a `contract.md` and a version for each model used in the project, and the host folders are generated from it. If a skill is not justified, the smaller thing that fits exists instead.

**Proof:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py` ends with `0 error(s)`. Then one use of the skill on a real case, or a plain statement that it was not tried. The work is finished when every variant in use has a version or a line in the contract that says why not.

Not for a single rule or command; that is a line in `AGENTS.md` (`write-agent-docs`).

## Before you write

- If the project has no `.agents/agent-docs.json`, the format is not installed. From a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO`, run `python3 REPO/tools/agent_docs.py install --project PATH`. If it finds no sessions to choose from, add `--variant HOST=VARIANT` for your model and any others the user names (`which --model ID` prints the variant). An install leaves slots in `AGENTS.md` and `.agents/models/`, which `check.py` counts as errors. Fill them with `write-agent-docs`.
- If the user wants only the skill and no install, read the same files in `REPO/format/` and `REPO/variants/`, and skip the two scripts. `python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants to write. Put each finished `SKILL.md`, with its scripts and references next to it, into the folder that its host reads (`REPO/docs/hosts.md`). If several models read one folder, the version for the least capable of them goes there. The contract goes into your answer and not into a host folder.
- Read `.agents/format/skills.md`. Its first section decides whether a new skill is justified: the task comes back, there is a source for the procedure, and the result can be checked. If one of these is missing, say which smaller form fits and make that. An existing skill that the user wants to keep is converted anyway; report the condition it fails.
- `.agents/agent-docs.json` lists the variants in use. For each, read `.agents/format/<variant>/guide.md` and the `SKILL.md` template next to it before writing its version.

## Limits

- The contract comes first. Every version then reaches the same outcome with the same limits and facts, and differs only in order, detail, tone and length.
- Write each version for its model, not for yourself. A model that should not run the skill gets a line ``No version for `variant`: reason`` in the contract.
- The name of a new skill is a verb and an object, unique among project and personal skills. An existing skill keeps its name; report it if it breaks this rule. `AGENTS.md` names the skill under `Where to look`, with the condition for using it, because Codex shows a model only the names of skills. If there is no `AGENTS.md`, the line goes into the report.
- An approval in the skill names one action and its effect. A limit that has an exception contains the exception.
- Run each command in the skill once, which needs no approval. If one is slow, paid or destructive, or cannot run here, mark it "not run" instead. Put a fixed series of commands into a script and run the script.
- The folders listed under `generated` in `.agents/agent-docs.json` are written by `sync.py`. Change the sources instead.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not put the files somewhere else.

## Converting an existing skill

A folder behind a link to a place outside the project, or one that a plugin, submodule or lock file names, belongs to something else. Leave it and report it.

Behaviour, limits, frontmatter fields, scripts and references carry over. A field that is a limit, such as `disable-model-invocation`, stays or becomes a sentence in every version, as `.agents/format/skills.md` says. Order matters here, because the generated skill takes the old one's place under the same name:

1. Write the contract from the old text, then the versions. Copy scripts and references into the source folder. Only `scripts/`, `references/`, `assets/` and `agents/` reach the hosts, so other files go into one of them. Paths in the text follow the files that moved.
2. Compare the old folder with the sources. Everything it did has to be there.
3. Delete the old folder. If git holds it unchanged or a copy exists, this is part of the conversion and needs no separate approval. Otherwise ask first. A host folder that is only a link to it goes with it. A folder or link whose host is not in `.agents/agent-docs.json`, such as `.claude/skills/` without Claude Code, stays after the conversion, because nothing writes the skill there again. If such a link leads nowhere now, point it to the generated folder. `plan` says so next to its name. Name the folder in the report.
4. Run `sync.py`, which does not overwrite a file it did not write.

## Report

The skill's name and purpose, the versions written, what ran, frontmatter fields that were dropped, the folder of any copy that you or `install` made, and what was not tried and with which models.
