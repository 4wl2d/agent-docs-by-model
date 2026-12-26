---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

**Result:** `.agents/skill-sources/<skill>/` holds a `contract.md` and a version for each model used in the project, and the host folders are generated from it. If a skill is not justified, the smaller thing that fits exists instead.
**Proof:** `python3 .agents/tools/check.py` ends with `0 error(s)`, and the skill was used once on a real case or the report says that it was not tried.

End the turn when the proof holds and the report is written, or when only a question to the user is left. If two different fixes for the same error fail, finish the rest and end with the error in the report.

A single rule or command is a line in `AGENTS.md`; use `write-agent-docs`.

## Limits

- Every version reaches the outcome of the contract with the same limits and facts. Versions differ only in order, detail, tone and length.
- The name of a new skill is a verb and an object, unique among project and personal skills. A skill that already exists keeps its name; say in the report if it breaks this rule.
- `sync.py` writes the folders listed under `generated` in `.agents/agent-docs.json`. Change the sources, not those folders.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files somewhere else.
- Do not run a slow, paid or destructive command only to check it.

## Steps

Do each step first and describe it afterwards.

1. Open `.agents/agent-docs.json`.
   - It exists: it lists the variants to write.
   - It is missing: from a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO`, run `python3 REPO/tools/agent_docs.py install --project PATH`.
   - The install prints `no recent sessions to choose from`: run it again with `--variant HOST=VARIANT` for your model and for each other model the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant, and `which --model ID` the variant of another model.
   - The install wrote files: fill the slots in `AGENTS.md` and `.agents/models/` with `write-agent-docs`, because `check.py` counts empty slots as errors.
   - The user wants only the skill, without an install: use `REPO/format/` and `REPO/variants/` in place of `.agents/format/`. `python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants to write. In place of step 8, put each finished `SKILL.md`, with its scripts and references next to it, into the folder that its host reads, which `REPO/docs/hosts.md` lists. If several models read one folder, the version for the least capable of them goes there. The contract goes into the report and not into a host folder.
2. Read `.agents/format/skills.md` and decide. A skill is justified if the task comes back, there is a source for the procedure, and the result can be checked.
   - The folder of an existing skill lies behind a link to a place outside the project, or a plugin, submodule or lock file names it: it belongs to something else. Leave it as it is and report it.
   - All three hold: go on.
   - One is missing for a new skill: say which smaller form from that page fits, make that, and finish with the report.
   - One is missing for a skill that already exists: go on, and say so in the report.
3. Write or change `contract.md` before any version. For a skill that already exists, take over its behaviour, limits and frontmatter fields, and copy its scripts and references into the source folder. A field that is a limit, such as `disable-model-invocation`, stays or becomes a sentence in every version, as `.agents/format/skills.md` says. Only `scripts/`, `references/`, `assets/` and `agents/` reach the hosts, so other files go into one of them, and the text gets the new path.
4. For each variant, read `.agents/format/<variant>/guide.md` and the `SKILL.md` template next to it, then write `<variant>.md`. Write for that model, because what helps you may be wrong for it. A model that should not run the skill gets a line ``No version for `variant`: reason`` in the contract.
5. Run each command in the skill once, or mark it "not run" with the reason. Put a fixed series of commands into a script in `scripts/` and run the script.
6. Name the skill under `Where to look` in `AGENTS.md`, with the condition for using it, such as "Tagging a version: skill `write-release-notes`". Codex shows a model only the names of skills. If there is no `AGENTS.md`, put this line into the report.
7. Only if the skill had a folder of its own before you wrote the sources, and that folder is not listed under `generated`: compare the old folder with the sources, point by point. Then delete the old folder, because the generated one takes its place and `sync.py` does not overwrite a file it did not write. A host folder that is only a link to the old one goes with it. A folder or link whose host is not in `.agents/agent-docs.json`, such as `.claude/skills/` without Claude Code, stays after the conversion, because nothing writes the skill there again. If such a link leads nowhere now, point it to the generated folder. `plan` says so next to its name. Name the folder in the report.
   - `git ls-files FOLDER` lists its files and `git status --short --ignored FOLDER` prints nothing: delete it.
   - Any other result, also in a project without git: copy the folder to a new temporary folder, then delete it.
8. Run `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`.
   - `0 error(s)`: go on.
   - `already exists` or `is a link to another skill folder`: something old is still there; go back to step 7 for it.
   - Other errors: fix the sources they name and run both again.
9. Use the skill once on a real case. If there is none, or it would change something that needs approval, say in the report that it was not tried.

## Report

The skill's name and purpose, the versions written, what ran with the last line of `check.py`, dropped frontmatter fields, the folder of any copy that you or `install` made, and what was not tried and with which models.
