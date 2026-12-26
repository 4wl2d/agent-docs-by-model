---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

**Result:** `.agents/skill-sources/<skill>/` holds a `contract.md` and one version for each variant listed in `.agents/agent-docs.json`, and the host folders are generated from them. If a skill is not justified, the smaller thing that fits exists instead.
**Check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. It passes when the last line starts with `0 error(s)`. Reading the files again does not count as the check.

Not for one rule or one command. For that, use `write-agent-docs`.

## Limits

- Write only steps that have a source: a doc, a script, the old skill, or a run that worked.
- Every version has the outcome, limits and facts of the contract. Only order, detail, tone and length may differ.
- Run each command of the skill once. If it is slow, costs money, changes data or cannot run here, write "not run" next to it with the reason.
- Do not edit the folders listed under `generated` in `.agents/agent-docs.json`. `sync.py` writes them.
- Delete an old skill folder only as step 7 says, because the only copy may be there.

## Steps

Run every command in the root folder of the project. `git rev-parse --show-toplevel` prints it.

1. Look for `.agents/agent-docs.json`. If it is missing, install the format as described under "Not installed".
2. Read `.agents/format/skills.md`.
3. Decide if a skill is justified. If the skill exists already, go to step 4. If one of the three things below is missing for it, say so in the report. A new one needs three things: the task comes back with an order or format that the code does not show, there is a source for the procedure, and the result can be checked.

   | Answer | What to do |
   |---|---|
   | All three hold | Go to step 4 |
   | No, it is one fact or rule | Add a line to `AGENTS.md`, then report |
   | No, it is a fixed series of commands | Write a script and a line about it in `AGENTS.md`, then report |
   | No, it is general advice, or happens only once | Write nothing, and say so in the report |
   | You cannot tell | Ask the user |

4. Run `ls .agents/skill-sources .agents/skills .claude/skills .kent/skills ~/.agents/skills ~/.claude/skills ~/.codex/skills ~/.kent/skills ~/.hermes/skills`. It shows the names in use, and errors about missing folders are normal. A new skill needs a name that is not in the list: a verb and an object, such as `write-release-notes`. An old skill keeps its name. Then write `.agents/skill-sources/<skill>/contract.md` with the headings Outcome, Use when, Not when, Must hold, Check.
   - The skill is already in `.agents/skill-sources/`: change its contract first, then each version in step 5. Skip step 7.
   - An old skill in another folder: its limits, commands, paths and numbers go under Must hold. Copy its `scripts/`, `references/` and `assets/` folders into the source folder. Any other file except `SKILL.md` goes into `references/`, and the text gets the new path.
   - A fixed series of commands goes into `scripts/`, and the skill runs it through its interpreter, such as `bash .agents/skill-sources/<skill>/scripts/build.sh`.
5. Write one version for each variant in `.agents/agent-docs.json`. Read `.agents/format/<variant>/guide.md` and the `SKILL.md` template next to it. Copy the template to `.agents/skill-sources/<skill>/<variant>.md`, and fill the slots from the contract. Delete the first two lines, so that the file starts with `---`. Follow that guide, even if you would work differently. For a model that should not run this skill, write no version and add this line to the contract: ``No version for `variant`: reason``.
6. Take each point under Must hold and look for it in every version. Add what is missing.
7. Remove the old folder, if there was one. `sync.py` does not overwrite a file that it did not write.

   | The old folder | What to do |
   |---|---|
   | All its limits, commands and files are in the sources, `git status --short --ignored OLD_FOLDER` prints nothing, and `git ls-files OLD_FOLDER` lists its files | Delete it |
   | One of these is not true | Ask the user before you delete it |
   | The same skill is in several folders with the same text | Do this for each folder |
   | The same skill is in several folders with different text | Ask the user which text is right |

8. Run the check.

   | What you see | What to do |
   |---|---|
   | `already exists` | Step 7 is not done for that folder |
   | `no version for` | Do step 5 for that variant |
   | `unfilled slot` in `AGENTS.md` or `.agents/models/` | The format is new here. Fill the slots with `write-agent-docs` |
   | `write refused` | Ask the user for approval to run the command outside the sandbox. Do not write to another folder |
   | Another error | Fix what the line names. After two tries with the same error, stop and report it |
   | A warning | Fix it, or explain it in the report. An old skill keeps its name in spite of a warning |
   | The scripts cannot run | Write "not checked" and the error message in the report |

9. Use the skill once on a real case. If there is none, or it needs an approval, write "not tried".

You are finished when every variant has a version or a "No version for" line, and the check passed after your last edit. A list of versions still to write is not the end.

## Not installed

Clone `https://github.com/4wl2d/agent-docs-by-model` into a new temporary folder, called `REPO` here, and run `python3 REPO/tools/agent_docs.py install --project PATH`, where `PATH` is the project folder. If the output asks for `--variant HOST=VARIANT`, ask the user which hosts and models they use, and run it again with one such option for each, such as `--variant claude-code=claude-haiku`. `python3 REPO/tools/agent_docs.py which --model MODEL` prints the variant.

If the user wants only the skill, do not install. Read `REPO/format/skills.md` and `REPO/variants/<variant>/` in place of `.agents/format/`, and skip step 8. `python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants and writes nothing. If it prints `no sessions here`, ask the user for the models.

## Report

The skill's name and purpose, or what you made instead. The versions written. The commands that ran, and those marked "not run". What was not tried, and with which models. The last line of `check.py`.
