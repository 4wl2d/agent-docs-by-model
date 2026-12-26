---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

**Result:** `.agents/skill-sources/<skill>/` holds a `contract.md` and a version for each model used in the project, and the host folders are generated from it. If a skill is not justified, the smaller thing that fits exists instead.

**Done when:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py` ends with `0 error(s)`. The skill was used once on a real case, or the report says that it was not tried.

Not for a single rule or command; that is a line in `AGENTS.md` (`write-agent-docs`).

## Limits

- Every version reaches the same outcome with the same limits and facts as the contract. Only order, detail, tone and length differ.
- Do not edit the folders listed under `generated` in `.agents/agent-docs.json`. Change the sources.
- Run each command in the skill once, or mark it "not run". Do not run a slow, paid or destructive command just to check it.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files somewhere else.
- Write or change only the skill you were asked for. Suggest others in the report.

If a detail is unclear and the source of the procedure does not settle it, choose the most sensible option, go on, and name the choice in the report.

## Steps

1. Look for `.agents/agent-docs.json`. If it is missing, the format is not installed. From a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO`, run `python3 REPO/tools/agent_docs.py install --project PATH`. If it finds no sessions to choose from, add `--variant HOST=VARIANT` for your model and for each other model the user names (`which --model ID` prints the variant). After an install, fill the slots in `AGENTS.md` and `.agents/models/` with `write-agent-docs`, because `check.py` counts empty slots as errors. If the user wants only the skill and no install, read the same files in `REPO/format/` and `REPO/variants/` and leave out the two scripts.
2. Read `.agents/format/skills.md` and decide whether a new skill is justified. All three have to hold: the task comes back, there is a source for the procedure, and the result can be checked. If one is missing, say which smaller form fits, make that, and go to the report. An existing skill that you were asked to convert or change stays a skill; name a missing condition in the report.
3. Choose the name: a verb and an object, unique among project and personal skills. A converted skill keeps its name if it fits this.
4. Write or change `contract.md` first. For an existing skill, take the behaviour, limits, scripts and references from the old text.
5. For each variant listed in `.agents/agent-docs.json`, read `.agents/format/<variant>/guide.md` and the `SKILL.md` template next to it, then write its version. Follow the guide even where you would want something else, because another model reads the result. A model that should not run the skill gets a line ``No version for `variant`: reason`` in the contract.
6. Put a fixed series of commands into a script in the source folder, and let the skill run the script.
7. Converting an existing skill: do the three steps below now.
8. Run the two scripts from "Done when". Fix the errors and run both again.
9. Use the skill once on a real case if that is possible here.

## Converting an existing skill

The generated skill takes the old one's place under the same name, and `sync.py` refuses to overwrite a file it did not write. So the old folder has to go first:

1. Copy scripts and references into the source folder. Only `scripts/`, `references/` and `assets/` reach the hosts, so other files go into one of them.
2. Compare the old folder with the sources, line by line for limits and commands. Add what is missing. Then make sure that the old text can be restored: `git ls-files OLD_FOLDER` lists its files and `git status --short --ignored OLD_FOLDER` prints nothing. Otherwise copy the folder to a temporary folder and name the copy in the report.
3. Delete the old folder. Step 8 above then writes the new one.

## Report

- The skill's name and purpose, and the versions written, with full paths.
- What ran, with the result.
- What was not tried, and with which models.
- What you assumed, and anything from an old skill that did not carry over.
