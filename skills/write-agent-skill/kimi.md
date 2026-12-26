---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when the user wants a repeated procedure turned into a skill, or an existing skill changed or made to work for more models. Not for using a skill, or for a single rule or command."
---

# Write agent skill

**Result:** `.agents/skill-sources/<skill>/` holds a `contract.md` and a version for each model used in the project, and the host folders are generated from it. If a skill is not justified, the smaller thing that fits exists instead.
**Proof:** `python3 .agents/tools/check.py`. Expected: the last line starts with `0 error(s)`.

A single rule or command is a line in `AGENTS.md`; use `write-agent-docs`.

## Scope

- Work on the one skill in the request. If you see another candidate, name it in the report and do not write it.
- Change only `.agents/skill-sources/<skill>/`, the skill's line in `AGENTS.md`, and the old folder of a skill that you convert. If a smaller form fits, change only the file it belongs in. If step 1 installs the format, fill its slots too. Without an install, write nothing to `.agents/skill-sources/`; write the skill's folder that each host reads.
- Do not edit the folders listed under `generated` in `.agents/agent-docs.json`. A script writes them.
- Leave a skill as it is if its folder lies behind a link to a place outside the project, or if a plugin, submodule or lock file names it. It belongs to something else. Name it in the report.
- Do not add behaviour, limits or facts that the source does not have. All versions reach the same outcome with the same limits and facts.
- Do not run a slow, paid or destructive command just to check it.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files somewhere else.
- If the source leaves a step open that would change the outcome, stop and ask.

## Checklist

Do every step, in this order. A step is done when you have seen its result. "Conversion" means that the skill already existed when you started, without a folder in `.agents/skill-sources/`.

1. Look for `.agents/agent-docs.json`. Result: it exists and lists the variants to write.
   If it is missing, get a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO`, and run `python3 REPO/tools/agent_docs.py install --project PATH`. If it prints `no recent sessions to choose from`, run it again with `--variant HOST=VARIANT` for your model and for each other model the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant, and `which --model ID` the variant of another model. Then fill the slots in `AGENTS.md` and `.agents/models/` with `write-agent-docs`, because `check.py` counts empty slots as errors.
   If the user wants only the skill and no install, read `REPO/format/` and `REPO/variants/` in place of `.agents/format/`. `python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants to write. In place of step 9, put each finished `SKILL.md`, with its scripts and references next to it, into the folder that its host reads, which `REPO/docs/hosts.md` lists. If several models read one folder, the version for the least capable of them goes there. Put the contract into the report and not into a host folder.
2. Read `.agents/format/skills.md`. Result: you can answer three questions: does the task come back, is there a source for the procedure, can the result be checked?
   If one answer is no for a new skill, say which smaller form from that page fits, make that, and go to the report. If it is no for a skill that already exists, go on and say so in the report.
3. Choose the name: a verb and an object. Look in the skill folders of the project and of the user. A skill that already exists keeps its name; say in the report if it is not a verb and an object, or not unique. Name the skill under `Where to look` in `AGENTS.md`, with the condition for using it, such as "Tagging a version: skill `write-release-notes`", because Codex shows a model only the names of skills. If there is no `AGENTS.md`, put this line into the report. Result: no other skill has this name, and `AGENTS.md` names the skill, or the report says why not.
4. Write or change `contract.md` before any version. For a conversion, take behaviour, limits and frontmatter fields from the old text, and copy its scripts and references into the source folder. A field that is a limit, such as `disable-model-invocation`, stays or becomes a sentence in every version, as `.agents/format/skills.md` says. Only `scripts/`, `references/`, `assets/` and `agents/` reach the hosts, so other files go into one of them, and the text gets the new path. Result: outcome, limits and check are in the contract.
5. For each variant, read `.agents/format/<variant>/guide.md` and the `SKILL.md` template next to it, then write `<variant>.md`. Follow that guide, not what would suit you. Result: every variant has a file, or a line ``No version for `variant`: reason`` in the contract.
6. Run each command in the skill once. Put a fixed series of commands into a script in `scripts/` and run the script. Result: each command works, or is marked "not run" with the reason.
7. Only for a conversion: compare the old folder with the sources. Result: every rule, limit, script and reference of the old skill is in the sources, and dropped frontmatter fields are noted for the report.
8. Only for a conversion: run `git ls-files FOLDER` and `git status --short --ignored FOLDER` for the old folder. If the first lists its files and the second prints nothing, delete the folder. Otherwise, also in a project without git, copy it to a new temporary folder first and then delete it. A host folder that is only a link to the old one goes with it. A folder or link whose host is not in `.agents/agent-docs.json`, such as `.claude/skills/` without Claude Code, stays after the conversion, because nothing writes the skill there again. If such a link leads nowhere now, point it to the generated folder. `plan` says so next to its name. Name the folder in the report. Result: every other old folder is gone and its text can be restored.
9. Run `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. Result: `0 error(s)`.
   If `sync.py` says `already exists` or `is a link to another skill folder`, something old is still there. Do steps 7 and 8 for it.
10. Use the skill once on a real case, unless it would do something that needs approval. Result: the outcome in the contract, or a sentence in the report that it was not tried.
11. Read this list again. Result: every step has its result or does not apply.

If `check.py` still shows the same error after three attempts to fix it, stop and report the error.

## Report

- The skill's name and purpose, and the versions written.
- What ran, with the last line of `check.py`.
- Dropped frontmatter fields, and the folder of any copy that you or `install` made.
- What was not tried, and with which models.
