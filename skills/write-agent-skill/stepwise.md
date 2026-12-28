---
name: write-agent-skill
description: "Write or convert a skill with a version per grade of model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

**Result:** `.agents/skill-sources/<skill>/` holds a version for each grade of model in use, and the host folders are generated from it. If a skill is not justified, the smaller thing that fits exists instead.
**Check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. It passes when the last line starts with `0 error(s)`. Reading the files again does not count as the check. The request for this job is also the user's request to run this check and the commands of the skill.

For one rule or one command, use `write-agent-docs` instead.

## Limits

- Write only steps that have a source: a doc, a script, the old skill, or a run that worked.
- Every version has the same result, limits, facts and commands. Only order, detail and length may differ.
- Run each command of the skill once. If it is slow, costs money, changes data or cannot run here, write "not run" next to it with the reason.
- Do not edit the folders listed under `generated` in `.agents/agent-docs.json`. `sync.py` writes them.
- Delete an old skill folder only as step 8 says, because the only copy may be there.
- If a write is refused, ask the user for approval to run that step outside the sandbox. Do not write to another folder.

## Steps

Run every command in the root folder of the project. `git rev-parse --show-toplevel` prints it.

1. Look for `.agents/agent-docs.json`. If it is missing, do "Install" first.
2. Read `.agents/format/skills.md`.
3. Decide if a skill is justified. A new one needs three things: the task comes back with an order or format that the code does not show, there is a source for the procedure, and the result can be checked.

   | Answer | What to do |
   |---|---|
   | An old skill in the project, and `realpath OLD_FOLDER` prints a place outside it, or a plugin, submodule or lock file names it | It belongs to something else. Change nothing, and report it |
   | Any other old skill | Go to step 4, and report which of the three things is missing, if any |
   | All three hold | Go to step 4 |
   | No, it is one fact or rule | Add a line to `AGENTS.md`, then report |
   | No, it is a fixed series of commands | Write a script and a line about it in `AGENTS.md`, then report |
   | No, it is general advice, or happens only once | Write nothing, and report that |
   | You cannot tell | Ask the user |

4. Choose the name. An old skill keeps its name. A new one is a verb and an object, such as `write-release-notes`, and is not in the list that `ls .agents/skill-sources .agents/skills .claude/skills .kent/skills ~/.agents/skills ~/.claude/skills ~/.codex/skills ~/.kent/skills ~/.hermes/skills` prints. Errors about missing folders are normal. Create `.agents/skill-sources/<skill>/`.
5. Copy what the skill needs into that folder.
   - From an old skill: the folders `scripts/`, `references/`, `assets/` and `agents/`. Any other file except `SKILL.md` goes into `references/`, and the text gets the new path.
   - A fixed series of commands goes into `scripts/`, and the skill runs it through its interpreter, such as `bash .agents/skill-sources/<skill>/scripts/build.sh`.
6. Write the versions. `.agents/agent-docs.json` has the variants in use under `hosts` and the grade of each under `registry`. Do this for each of these grades, in the order `outcome`, `stepwise`, `scripted`:
   - Copy `.agents/format/skill/<grade>.md` to `.agents/skill-sources/<skill>/<grade>.md`.
   - Follow the comment at its top, even if you would work differently. Fill the slots, delete the lines that do not apply, and delete the comment, so that the file starts with `---`.
   - The first version has to hold every limit, command, path and number of the old skill. Compare each later version with the first, and add what is missing.
   - The frontmatter fields of an old skill besides `name` and `description` go unchanged into every version. For `disable-model-invocation: true`, also write "Start this skill only when the user asks for it by name."
   - If the job is too hard for a grade, write only this below the title: "This skill has no version for your model: REASON. Tell the user, and stop."
7. If `AGENTS.md` does not name the skill, add its condition and name under `Where to look`, such as "Tagging a version: skill `write-release-notes`", because Codex shows a model only the names of skills.
8. Remove the old folder, if there was one. `sync.py` does not overwrite a file that it did not write.

   | The old folder | What to do |
   |---|---|
   | Its host is not in `.agents/agent-docs.json` (`plan` says `this folder stays` or `this link stays`) | Keep it and report it, because nothing writes the skill there again |
   | All its limits, commands and files are in the sources, `git status --short --ignored OLD_FOLDER` prints nothing, and `git ls-files OLD_FOLDER` lists its files | Delete it |
   | One of these is not true | Ask the user before you delete it |
   | Another skill folder, whose host is in `agent-docs.json`, is only a link to it | Delete the link too, with `rm LINK` and no slash at the end |
   | The same skill is in several folders | Do this for each folder. If the texts differ, ask the user which one is right |

9. Run the check.

   | What you see | What to do |
   |---|---|
   | `already exists` or `is a link to another skill folder` | Step 8 is not done for that folder |
   | `no stepwise.md` or the same for another grade | Do step 6 for that grade |
   | `outside the shared standard` | Delete that field from every version and report it. A limit becomes a sentence in every version |
   | An error about `AGENTS.md` | Finish the docs with `write-agent-docs` |
   | Another error | Fix what the line names. After two tries with the same error, stop and report it |
   | A warning | Fix it, or explain it in the report. Do not rename an old skill |
   | The scripts cannot run | Write "not checked" and the error message in the report |

10. Use the skill once on a real case. If there is none, or it needs an approval, write "not tried".

You are finished when every grade in use has its file, and the check passed after your last edit. A list of versions still to write is not the end.

## Install

Clone `https://github.com/4wl2d/agent-docs-by-model` into a new temporary folder, called `REPO`, and run `python3 REPO/tools/agent_docs.py install --project .`. If the output asks for `--variant HOST=VARIANT`, ask the user for the hosts and models, and run it again with one option for each. `python3 REPO/tools/agent_docs.py which --model ID` prints the variant. If the user wants only the skill, do not install. Do what `REPO/docs/without-install.md` says.

## Report

The skill's name and purpose, or what you made instead. The versions written. The commands that ran, and those marked "not run". Folders that stayed, and the folder with copies, if there is one. What was not tried, and with which models. The last line of `check.py`.
