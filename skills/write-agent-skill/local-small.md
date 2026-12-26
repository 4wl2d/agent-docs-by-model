---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

Result: `.agents/skill-sources/NAME/` holds a `contract.md` and one version for each model used in the project, and the check prints `0 error(s)`. If a skill is not justified, the smaller form from step 2 exists instead.

Do one skill per session.

## Limits

1. Do not delete a skill folder. In step 6 you ask the user to do it.
2. Write only steps that stand in an existing doc, script or skill, or that the user gives you. If there is no source, ask for one and stop.
3. Copy the limits, facts and commands from the contract word for word into every version.
4. Do not edit the folders listed under `generated` in `.agents/agent-docs.json`.
5. If a write to `.agents/` is refused, ask the user to approve that step outside the sandbox. Do not write to another folder.

## Steps

Run the commands in the root folder of the project, which `git rev-parse --show-toplevel` prints. NAME is the name of the skill.

1. Read `.agents/agent-docs.json`. The names under `variants` are the versions to write. If the file is missing, get a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called REPO, and run `python3 REPO/tools/agent_docs.py install --project .`. If it asks for `--variant HOST=VARIANT`, ask the user for the host and the model, and run it again with that option. `python3 REPO/tools/agent_docs.py which --model MODEL` prints the variant. If the user wants no install, read `REPO/format/skills.md` and `REPO/variants/` instead of `.agents/format/`, and leave out the last command.

2. Read `.agents/format/skills.md` and the source of the procedure. If the skill exists already, go to step 3, and if the last row does not fit it, say so under `Open` in the report. Otherwise decide:

| What it is | Do this |
|---|---|
| one rule or fact | write a line in `AGENTS.md`, then stop |
| a fixed list of commands | write a script and a line under `Commands` in `AGENTS.md`, then stop |
| a task that happens only once, general advice, or a result that nobody can check | tell the user why it is no skill, then stop |
| a task that comes back and has a result to check | go to step 3 |

3. An existing skill keeps its name. A new name is a verb and an object, such as `write-release-notes`. Run `ls .agents/skill-sources .agents/skills .claude/skills .kent/skills ~/.agents/skills ~/.claude/skills ~/.codex/skills ~/.kent/skills ~/.hermes/skills` and choose a name that is not in the list. Errors about missing folders are normal.

4. Write `.agents/skill-sources/NAME/contract.md`, or change it first if it exists. Use this form. The values are an example:

    # Contract: write-release-notes

    **Outcome.** `CHANGELOG.md` has a section for the new tag.
    **Use when** a tag was created. **Not when** the user asks for a commit message.

    ## Must hold
    1. Ask before pushing.

    ## Check
    `npm run lint:changelog` ends without an error.

    ## Required text
    - contains: `npm run lint:changelog`

For an existing skill, copy every rule, limit and command into the contract. Copy its scripts into `scripts/`, its assets into `assets/` and every other file except `SKILL.md` into `references/`, next to the contract.

Put a fixed series of commands into one script in `scripts/`. In the skill, call a script with its interpreter and its full path, such as `bash .agents/skill-sources/NAME/scripts/build.sh`.

Run each command or script that only tests, builds or lints once. Write `(not run: REASON)` after every other command.

5. For each VARIANT from step 1, one at a time: read `.agents/format/VARIANT/guide.md` and `.agents/format/VARIANT/SKILL.md`. Fill that template from the contract. Leave out its first two lines, so that the file starts with `---`. Save it as `.agents/skill-sources/NAME/VARIANT.md`. If the user says that a model should not run the skill, add the line ``No version for `VARIANT`: REASON`` to the contract instead.

6. Only for an existing skill that was not in `.agents/skill-sources/` before: tell the user "The new sources are in `.agents/skill-sources/NAME/`. Compare them with the old folder, and delete the old folder if nothing is missing and it is in git." Wait for the answer. If the old folder stays, the last command prints an error about it. Put that error under `Open`.

## Finish

Last command: `python3 .agents/tools/sync.py; python3 .agents/tools/check.py`. It is right when it prints `0 error(s)`. Leave an `unfilled slot` in `AGENTS.md` or `.agents/models/` as it is, and write under `Open` that the skill `write-agent-docs` has to fill it. Fix the first other error and run it again, at most five times.

Then use the skill once on a real case, or write `not tried`. Report:

    Skill: NAME and purpose
    Versions: VARIANT, for each
    Commands run: COMMAND, last line of its output, or none
    Not run: COMMAND and reason, or none
    Tried: the case, the model and the result, or not tried
    Open: what is unknown or needs the user
