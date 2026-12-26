---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

**Result:** `.agents/skill-sources/<skill>/` holds a `contract.md` and a version for each model used in the project, and the host folders are generated from it. If a skill is not justified, the smaller thing that fits exists instead.

**Finished when:** `python3 .agents/tools/sync.py` ran, then `python3 .agents/tools/check.py` ends with `0 error(s)`, the skill was used once on a real case or the report says that it was not tried, and the report is written.

Not for a single rule or command. That is a line in `AGENTS.md`; use `write-agent-docs`.

## Approvals and limits

- Ask the user before deleting an old skill folder that is not committed in git, because it cannot be restored.
- Leave a skill folder as it is if it lies behind a link to a place outside the project, or if a plugin, submodule or lock file names it. It belongs to something else. Name it in the report.
- Do not run a slow, paid or destructive command just to check it. Mark it "not run" in the skill.
- If a write is refused, ask for approval to run that step outside the sandbox. Codex's default sandbox makes `.agents/` read-only. Do not write the files somewhere else.
- Do not edit generated folders. They are listed under `generated` in `.agents/agent-docs.json`.
- All versions of a skill have the same outcome, limits and facts. Only order, detail, tone and length differ.

## Steps

1. **Check that the format is installed.** Look for `.agents/agent-docs.json` in the project.
   - It is there: go on.
   - It is missing: get a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO` here, and run `python3 REPO/tools/agent_docs.py install --project PATH`. If it prints `no recent sessions to choose from`, ask the user which hosts and models are used here. Find each variant with `python3 REPO/tools/agent_docs.py which --model ID`, and run `install` again with `--variant HOST=VARIANT` for each. After the install, fill the slots in `AGENTS.md` and `.agents/models/` with `write-agent-docs`, because `check.py` counts empty slots as errors.
   - The user wants only the skill and no install: read the same files in `REPO/format/` and `REPO/variants/<variant>/`, and use a temporary folder in place of `.agents/skill-sources/`. `python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants to write. In place of step 7, put each finished `SKILL.md`, with its scripts and references next to it, into the folder that its host reads, which `REPO/docs/hosts.md` lists. If several models read one folder, the version for the least capable of them goes there. Put the contract into the report and not into a host folder.
2. **Decide if a new skill is justified.** Read `.agents/format/skills.md`. All three have to hold: the task comes back and cannot be guessed from the code, there is a source for the procedure, and the result can be checked. If one is missing, make the smaller form, report it, and stop here:
   - One fact or rule: a line in `AGENTS.md`.
   - A fixed series of commands: a script, with one line in `AGENTS.md`.
   - General advice: nothing.

   An existing skill is converted or changed as asked. If it fails one of the three conditions, say so in the report.
3. **Choose the name:** a verb and an object, such as `write-release-notes`. It has to be unique among the project's skills and the user's personal ones. An existing skill keeps its name; say in the report if it breaks this rule. Name the skill under `Where to look` in `AGENTS.md`, with the condition for using it, such as "Tagging a version: skill `write-release-notes`". Codex shows a model only the names of skills. If there is no `AGENTS.md`, put this line into the report.
4. **Write the contract** in `.agents/skill-sources/<skill>/contract.md`: outcome, when to use it and when not, what must hold, the check, and required text. When you change a skill, change the contract first. When you convert one, do item 1 of "Converting an existing skill" now.
5. **Test the commands.** Run each command of the skill once, or mark it "not run". Put a fixed series of commands into a script in `scripts/`, and run the script.
6. **Write one version per variant.** `.agents/agent-docs.json` lists them under `variants`. For each one:
   - Read `.agents/format/<variant>/guide.md` and the template `SKILL.md` next to it.
   - Write `.agents/skill-sources/<skill>/<variant>.md`, following the guide also where you would prefer something else for yourself.
   - If this model should not run the skill, write no version. Put the line ``No version for `variant`: reason`` in the contract, with the variant's name.
7. **Generate and check.** For a converted skill, do the section below first. Run `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. Fix each error in the sources and run both again. If the same error is still there after three different fixes, stop and report it.
8. **Try it once** on a real case, if there is one that is safe to run now.

## Converting an existing skill

Behaviour, limits, frontmatter fields, scripts and references carry over. A field that is a limit, such as `disable-model-invocation`, stays or becomes a sentence in every version, as `.agents/format/skills.md` says. `sync.py` does not overwrite a file it did not write, so the old folder has to go before step 7:

1. In step 4, copy the old scripts and references into the source folder. Only `scripts/`, `references/`, `assets/` and `agents/` reach the hosts, so other files go into one of them, and the text gets the new path.
2. After step 6, compare the old text with the contract and the versions, line by line. Add what is missing.
3. Check that the old folder is committed: `git status --short --ignored OLD_FOLDER` prints nothing, and `git ls-files OLD_FOLDER` lists its files. If one of the two is not so, ask the user before the next step. If the user says no, remove the new sources, keep the old skill and say so in the report.
4. Delete the old folder, and any host folder that is only a link to it. A folder or link whose host is not in `.agents/agent-docs.json`, such as `.claude/skills/` without Claude Code, stays after the conversion, because nothing writes the skill there again. If such a link leads nowhere now, point it to the generated folder. `plan` says so next to its name. Name the folder in the report. Go on with step 7, and compare the generated skill with the old text in git.

## Report

- The skill's name and purpose, or the smaller form you made and why.
- The versions written, and variants without a version.
- What ran, with its result, and what is marked "not run".
- Frontmatter fields that were dropped, and the folder of any copy that `install` made.
- Whether the skill was tried, and with which models it was not.
