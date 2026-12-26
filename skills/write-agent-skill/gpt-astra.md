---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

**Outcome:** `.agents/skill-sources/<skill>/` holds a `contract.md` and a version for each model used in the project, and the host folders are generated from it. If a skill is not justified, the smaller thing that fits exists instead.

**Complete when:** `python3 .agents/tools/sync.py` has run, `python3 .agents/tools/check.py` ends with `0 error(s)`, and the skill was used once on a real case or the report says that it was not tried.

The user's request wins over this file. A single rule or command is a line in `AGENTS.md`, see `write-agent-docs`.

## Sources

- First: `.agents/format/skills.md`. A new skill is justified if the task comes back, there is a source for the procedure, and the result can be checked. If one of these is missing, say which smaller form fits and make that. An existing skill that the user wants to keep is converted anyway, and the report names the condition it fails.
- Before writing a version: `.agents/format/<variant>/guide.md` and the `SKILL.md` template next to it. `.agents/agent-docs.json` lists the variants in use.
- If `.agents/agent-docs.json` is missing, the format is not installed. Run `python3 REPO/tools/agent_docs.py install --project PATH`, where `REPO` is a checkout of `https://github.com/4wl2d/agent-docs-by-model`, cloned into a temporary folder if there is none. If the install finds no sessions to choose from, add `--variant HOST=VARIANT` for your model and any others the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant, and `which --model ID` the variant of another model. An install leaves slots in `AGENTS.md` and `.agents/models/`. Fill them with `write-agent-docs`, because `check.py` counts them as errors.
- If the user wants the skill without an install, read the same files in `REPO/format/` and `REPO/variants/`, and leave out the two project scripts. `python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants to write. Put each finished `SKILL.md`, with its scripts and references next to it, into the folder that its host reads, which `REPO/docs/hosts.md` lists. If several models read one folder, the version for the least capable of them goes there. The contract goes into your answer, because no host uses it.

## Required

- Write the contract before the versions. Every version reaches the same outcome with the same limits and facts. Order, detail, tone and length may differ.
- Write each version for its model. A lighter model needs steps that you would leave out. For a model that should not run the skill, put ``No version for `variant`: reason`` in the contract.
- The name of a new skill is a verb and an object, unique among project and personal skills. Codex shows the model only the name, and lists two equal names side by side. An existing skill keeps its name, and the report says if it breaks this rule. For the same reason `AGENTS.md` names the skill under `Where to look`, with the condition for using it. If there is no `AGENTS.md`, the line goes into the report.
- Run each command in the skill once, or mark it "not run" with the reason. Do not run a slow, paid or destructive one, or a substitute for it, just to check it. Put a fixed series of commands into a script and run the script.
- Do not edit the folders listed under `generated` in `.agents/agent-docs.json`, because `sync.py` writes them again.
- Use the wording of the format in these files: its headings, `condition: file` lines, and limits that say "do not". Your usual writing style applies to the report.

Codex's default sandbox makes `.agents/` read-only, and the scripts then end with `write refused`. Ask for approval to run that step outside the sandbox. If the user says no, stop and report it. Do not write the skill to another folder, because it would drift from its source.

## Converting an existing skill

A folder behind a link to a place outside the project, or one that a plugin, submodule or lock file names, belongs to something else. Leave it and report it.

Behaviour, limits, frontmatter fields, scripts and references carry over. A field that is a limit, such as `disable-model-invocation`, stays or becomes a sentence in every version, as `.agents/format/skills.md` says. The order matters, because the generated skill takes the old one's place under the same name.

1. Write the contract from the old text, then the versions. Copy scripts and references into the source folder. Only `scripts/`, `references/`, `assets/` and `agents/` reach the hosts, so other files go into one of them. Paths in the text follow the files that moved.
2. Compare the old folder with the sources. Everything it did has to be there.
3. Delete the old folder if git holds it unchanged or a copy exists. Otherwise ask the user first, because the deletion is final. A host folder that is only a link to the old one goes with it. A folder or link whose host is not in `.agents/agent-docs.json`, such as `.claude/skills/` without Claude Code, stays after the conversion, because nothing writes the skill there again. If such a link leads nowhere now, point it to the generated folder. `plan` says so next to its name. Name the folder in the report.
4. Run `sync.py`. A `problem:` line with `already exists` or `was edited` names a file that someone else wrote or changed. Carry its content into the sources, then treat the file as in step 3.

## Report

The skill's name and purpose, the versions written, what ran, frontmatter fields that were dropped, the folder of any copy that you or `install` made, and what was not tried and with which models.
