---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

**Input:** a procedure with a source (a doc, a script, an old skill, or a run that worked), and the variants listed in `.agents/agent-docs.json`.
**Output:** `.agents/skill-sources/<skill>/` with a `contract.md` and one version for each variant, and the host folders generated from them. If a skill is not justified, the smaller thing that fits.
**Check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. It passes when the last line starts with `0 error(s)`.

The check, and running each command of the new skill once, are part of this skill and need no separate request.

For one rule or one command, use `write-agent-docs` instead.

## Limits

- Every version has the outcome, limits and facts of the contract. Only order, detail, tone and length may differ.
- If a command is slow, costs money, changes data or cannot run here, write "not run" next to it with the reason.
- Do not edit the folders listed under `generated` in `.agents/agent-docs.json`, because `sync.py` overwrites them.
- If a write to `.agents/` is refused (the tools print `write refused`), ask the user for approval to run that step outside the sandbox. If the user says no, stop and report it. Do not write to another folder, because the hosts would not find the skill.

## Steps

Run every command in the root folder of the project. `git rev-parse --show-toplevel` prints it.

1. Look for `.agents/agent-docs.json`. If it is missing, follow "Not installed" first.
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

4. Write `.agents/skill-sources/<skill>/contract.md` with exactly the headings Outcome, Use when, Not when, Must hold, Check.
   - The skill is already in `.agents/skill-sources/`: change its contract first, then each version in step 5. Skip step 7.
   - A new skill: its name is a verb and an object, such as `write-release-notes`, that is not in use. `ls .agents/skill-sources .agents/skills .claude/skills .kent/skills ~/.agents/skills ~/.claude/skills ~/.codex/skills ~/.kent/skills ~/.hermes/skills` shows the names in use. Errors about missing folders are normal.
   - An old skill in another folder: keep its name. If it is not a verb and an object, or another skill has it too, report that. Its limits, commands, paths and numbers go under Must hold. Copy its `scripts/`, `references/`, `assets/` and `agents/` folders into the source folder. Any other file except `SKILL.md` goes into `references/`, and the text gets the new path. Its frontmatter fields besides `name` and `description` go unchanged into every version. For `disable-model-invocation: true`, also write "Start this skill only when the user asks for it by name." under Must hold.
   - A fixed series of commands: put it in `scripts/`, and let the skill run it through its interpreter, such as `bash .agents/skill-sources/<skill>/scripts/build.sh`.
5. Write one version for each variant in `.agents/agent-docs.json`. Read `.agents/format/<variant>/guide.md` and the `SKILL.md` template next to it. Copy the template to `.agents/skill-sources/<skill>/<variant>.md`, keep its headings and fill the slots from the contract. Delete the first two lines, so that the file starts with `---`. Follow that guide, because that model is the reader. For a model that should not run this skill, add only this line to the contract: ``No version for `variant`: reason``.
6. Look for each point under Must hold in every version, and add what is missing. If `AGENTS.md` does not name the skill, add its condition and name under `Where to look`, such as "Tagging a version: skill `write-release-notes`", because Codex shows a model only skill names. If there is no `AGENTS.md`, put this line into the report.
7. Remove the old folder, if there was one. `sync.py` does not overwrite a file that it did not write.

   | The old folder | What to do |
   |---|---|
   | All its limits, commands and files are in the sources, `git status --short --ignored OLD_FOLDER` prints nothing, and `git ls-files OLD_FOLDER` lists its files | Delete it |
   | One of these is not true | Ask the user before you delete it, because it may be the only copy |
   | Another skill folder is only a link to it | Delete the link too, with `rm LINK` and no slash at the end |
   | The same skill is in several folders | Do this for each folder. If the texts differ, ask the user which one is right |

8. Run the check:

   | What you see | What to do |
   |---|---|
   | `already exists` or `is a link to another skill folder` | Step 7 is not done for that folder |
   | `no version for` | Do step 5 for that variant |
   | `outside the shared standard` | Delete that field from every version and report it. A limit becomes a sentence under Must hold and in every version |
   | An error about `AGENTS.md` or `.agents/models/` | Finish the docs with `write-agent-docs` |
   | Another error | Fix what the line names. After two tries with the same error, stop and report it |
   | A warning | Fix it, or explain it in the report. Do not rename an old skill |

9. Use the skill once on a real case. If there is none, or it needs an approval, write "not tried".

## Missing data

- A step has no source: leave it out and name the gap in the report.
- A slot of a template has no answer in the contract: delete its line.
- The old skill contradicts the code: ask the user which one is right.

## Not installed

Clone `https://github.com/4wl2d/agent-docs-by-model` into a new temporary folder, called `REPO`, and run `python3 REPO/tools/agent_docs.py install --project .`. If the output asks for `--variant HOST=VARIANT`, ask the user for the hosts and models, and run it again with one option for each. `python3 REPO/tools/agent_docs.py which --model MODEL` prints the variant.

If the user wants only the skill, do not install. Read `REPO/format/skills.md` and `REPO/variants/<variant>/` in place of `.agents/format/`. Use a temporary folder in place of `.agents/skill-sources/`. `python3 REPO/tools/agent_docs.py plan --project .` prints the variants. If it prints `no sessions here`, ask the user for the models. In place of step 8, save each version as `<skill>/SKILL.md` in the skill folder that `REPO/docs/hosts.md` names for its host, with its scripts and references next to it and their new paths in the text. If variants share a folder, save only the one with the highest `explicitness` in `REPO/registry/models.json`. The contract goes into the report only.

## Report

- Skill: its name and purpose, or what you made instead
- Versions: the variants written, and those left out with the reason
- Commands that ran, and those marked "not run"
- Copies: the folder that `install` printed, if any
- Tried: the case and result, or "not tried", and the untested models
- Check: the last line of `check.py`
- Open: what else a step told you to report

Stop when the check passes, or the smaller thing exists, and the report is written.
