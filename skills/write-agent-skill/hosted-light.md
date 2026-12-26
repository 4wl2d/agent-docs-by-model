---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

**Result:** `.agents/skill-sources/<skill>/` holds a `contract.md` and one version for each variant listed in `.agents/agent-docs.json`, and the host folders are generated from them. If a skill is not justified, the smaller thing that fits exists instead.
**Check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. It passes when the last line starts with `0 error(s)`.

Not for one rule or one command. For that, use `write-agent-docs`.

## Limits

- Write only steps that have a source: a doc, a script, the old skill, or a run that worked. Do not invent a step, command or path.
- Every version has the outcome, limits and facts of the contract. Only order, detail, tone and length may differ.
- Run each command of the skill once. If it is slow, costs money, changes data or cannot run here, write "not run" next to it with the reason.
- Do not edit the folders listed under `generated` in `.agents/agent-docs.json`. `sync.py` writes them.
- Delete an old skill folder only as step 7 says, because the only copy may be there.
- If a write to `.agents/` is refused, ask the user for approval to run that step outside the sandbox. Codex's default sandbox makes this folder read-only. Do not write to another folder, because the hosts would not find the skill.

## Steps

Run every command in the root folder of the project. `git rev-parse --show-toplevel` prints it.

1. **Look for `.agents/agent-docs.json`.**
   - It exists: go to step 2.
   - It is missing: clone `https://github.com/4wl2d/agent-docs-by-model` into a new temporary folder, called `REPO` here. Run `python3 REPO/tools/agent_docs.py install --project PATH`, where `PATH` is the project folder. If the output asks for `--variant HOST=VARIANT`, ask the user which hosts and models they use, and run it again with one such option for each, such as `--variant opencode=hosted-light`. `python3 REPO/tools/agent_docs.py which --model MODEL` prints the variant.
   - It is missing and the user wants only the skill, without an install: clone it too, read `REPO/format/skills.md` and `REPO/variants/<variant>/` where a step names `.agents/format/`. In place of step 8, save each version as `<skill>/SKILL.md` in the skill folder of its host, which the table in `REPO/docs/hosts.md` names. `python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants and writes nothing. If it prints `no sessions here`, ask the user for the models. The same line can suggest some.
2. **Read `.agents/format/skills.md`.**
3. **Decide if a skill is justified.** Answer three questions: Does the task come back, with an order or format that the code does not show? Is there a source for the procedure? Can the result be checked?
   - Three times yes: go to step 4.
   - No, and it is one fact or rule: add a line to `AGENTS.md`.
   - No, and it is a fixed series of commands: write a script, and a line about it in `AGENTS.md`.
   - No, and it is general advice or happens only once: write nothing.
   - You cannot tell: ask the user.

   After a "no", go to the report. A skill that exists already goes on to step 4 in any case; put the "no" in the report.
4. **Write `.agents/skill-sources/<skill>/contract.md`** with the headings Outcome, Use when, Not when, Must hold, Check.
   - The skill is already in `.agents/skill-sources/`: change its contract first, then each version in step 5. Skip step 7.
   - A new skill: the name is a verb and an object, such as `write-release-notes`, that no other skill of the project or the user has. `ls .agents/skill-sources .agents/skills .claude/skills .kent/skills ~/.agents/skills ~/.claude/skills ~/.codex/skills ~/.kent/skills ~/.hermes/skills` shows the names in use. Errors about missing folders are normal.
   - An old skill in another folder: keep its name. Its limits, commands, paths and numbers go under Must hold. Copy its `scripts/`, `references/`, `assets/` and `agents/` folders into the source folder. Any other file except `SKILL.md` goes into `references/`, and the text gets the new path. Its frontmatter fields besides `name` and `description` go unchanged into every version. For `disable-model-invocation: true`, also write "Start this skill only when the user asks for it by name." under Must hold.
   - A fixed series of commands: put it in `scripts/`, and let the skill run it through its interpreter, such as `bash .agents/skill-sources/<skill>/scripts/build.sh`.
5. **Write one version per variant.** For each variant in `.agents/agent-docs.json`, read `.agents/format/<variant>/guide.md` and the `SKILL.md` template next to it. Copy the template to `.agents/skill-sources/<skill>/<variant>.md`, and fill the slots from the contract. Delete the first two lines, so that the file starts with `---`. Follow the guide of that variant, even if you would work differently. If a model should not run this skill, write no version and add this line to the contract: ``No version for `variant`: reason``.
6. **Compare.** Go through Must hold point by point, and look for each point in every version. Add what is missing. Then look for the skill in `AGENTS.md`. If it is not there, add its condition and name under `Where to look`, such as "Tagging a version: skill `write-release-notes`", because Codex shows a model only the names of skills.
7. **Remove the old folder.** Only for an old skill. `sync.py` does not overwrite a file that it did not write, so the old folder has to go first.
   - Every limit, command and file of the old folder is in the sources, and `git status --short --ignored OLD_FOLDER` prints nothing, and `git ls-files OLD_FOLDER` lists its files: delete the folder.
   - One of these is not true: ask the user before you delete it.
   - Another skill folder is only a link to it: delete the link too, with `rm LINK` and no slash at the end.
   - Several folders hold this skill: do this for each folder. If the texts differ, ask the user which one is right.
8. **Run the check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`.
   - `already exists` or `is a link to another skill folder`: step 7 is not done for that folder.
   - `no version for`: do step 5 for that variant.
   - `outside the shared standard`: delete that field from every version and name it in the report. If it was a limit, write it as a sentence under Must hold and in every version.
   - An error about `AGENTS.md` or `.agents/models/`: the docs are not finished. Fix them with `write-agent-docs`.
   - Another error: fix what the line names. If the same error is there after two tries, stop and report it.
   - A warning: fix it, or explain it in the report. Do not rename an old skill.
9. **Try the skill once on a real case.** If there is none, or it would need an approval, write "not tried".

Finished when the check passes, or when the smaller thing from step 3 exists.

## Report

- Skill: its name and what it is for, or what you made instead
- Versions: the variants written, and those left out with the reason
- Commands that ran, and those marked "not run" with the reason
- Copies: the folder that `install` printed, if there is one
- Tried: the case and the result, or "not tried", and the models it was not tried with
- Check: the last line of `check.py`
