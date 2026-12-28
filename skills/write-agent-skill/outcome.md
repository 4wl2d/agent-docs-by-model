---
name: write-agent-skill
description: "Write or convert a skill with a version per grade of model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

**Result:** `.agents/skill-sources/<skill>/` holds a version for each grade of model in use, and the host folders are generated from it. If a skill is not justified, the smaller thing that fits exists instead.

**Proof:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py` ends with `0 error(s)`. Then one use of the skill on a real case, or a plain statement that it was not tried.

Not for a single rule or command; that is a line in `AGENTS.md` (`write-agent-docs`).

`.agents/format/skills.md` holds the form, the names, the limits and the three conditions that a new skill has to meet. If one is not met, make the smaller form that it names. An existing skill that the user wants to keep is converted anyway; report the condition it fails.

## Versions

`.agents/agent-docs.json` lists the variants in use under `hosts` and their grades under `registry`. Write the strongest grade first; it is the reference for result, limits, facts and commands. Make each other version from it with the template `.agents/format/skill/<grade>.md`, whose first comment says what that reader needs in addition. Write for that reader, not for yourself: what you would work out alone has to stand in the text for a weaker one. If the job is too hard for a grade, its version says only that, as the format describes.

## Limits

- Write only steps that have a source: a doc, a script, the old skill or a run that worked. Run each command in the skill once. If one is slow, paid or destructive, or cannot run here, mark it "not run" instead.
- A fixed series of commands goes into a script, and the skill runs the script.
- `AGENTS.md` names the skill under `Where to look`, with the condition for using it, because Codex shows a model only the names of skills.
- Do not edit the folders listed under `generated` in `.agents/agent-docs.json`.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files somewhere else.

## Converting an existing skill

A folder behind a link to a place outside the project, or one that a plugin, submodule or lock file names, belongs to something else. Leave it and report it.

Behaviour, limits, name, scripts and references carry over, also a frontmatter field that is a limit, such as `disable-model-invocation`. Only `scripts/`, `references/`, `assets/` and `agents/` reach the hosts, so other files go into one of them, and paths in the text follow the files.

The generated skill takes the place of the old one under the same name, and `sync.py` does not overwrite a file it did not write. So compare the old folder with the sources, delete it, and then run `sync.py`. Delete it only if git holds it unchanged, a copy exists or the user agrees. A host folder that is only a link to it goes with it. A folder or link stays if its host is not in `.agents/agent-docs.json` (`plan` says so next to its name), because nothing writes the skill there again; if such a link leads nowhere afterwards, point it to the generated folder. Name it in the report.

## If the project has no `.agents/agent-docs.json`

From a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO`, run `python3 REPO/tools/agent_docs.py install --project PATH`. If it finds no sessions to choose from, add `--variant HOST=VARIANT` for your model and any others the user names; `python3 REPO/tools/agent_docs.py which --model ID` prints the variant. After an install `AGENTS.md` has to be written too, as `write-agent-docs` says. If the user wants only the skill and no install, follow `REPO/docs/without-install.md`.

## Report

The skill's name and purpose, the versions written, what ran, frontmatter fields that were dropped, folders that stayed, the folder of any copy, and what was not tried and with which models.
