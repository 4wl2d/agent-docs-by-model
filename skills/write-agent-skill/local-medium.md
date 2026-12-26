---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

Result: `.agents/skill-sources/NAME/` holds a `contract.md` and one version for each model used in the project, and the check prints `0 error(s)`. If a skill is not justified, the smaller form from step 2 exists instead.

Do one skill per session.

## Limits

1. Do not delete an old skill folder unless both tests in step 6 pass or the user agrees.
2. The contract and every version have the same outcome, limits and facts. Only wording, order and length differ.
3. Write only steps that come from an existing doc, script, skill or a run that worked. If there is no such source, ask the user for one and stop.
4. Do not edit the folders listed under `generated` in `.agents/agent-docs.json`.
5. If a write to `.agents/` is refused, ask the user to approve that step outside the sandbox. Do not write to another folder.

If two limits conflict, follow the one with the lower number.

## Steps

Run the commands in the root folder of the project, which `git rev-parse --show-toplevel` prints. NAME is the name of the skill, VARIANT the name of a version. Read files together where you can, such as `cat FILE FILE`.

1. Read `.agents/agent-docs.json`. The names under `variants` are the versions to write. If the file is missing, get a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called REPO, and run `python3 REPO/tools/agent_docs.py install --project .`. If it asks for `--variant HOST=VARIANT`, ask the user for the host and the model, and run it again with that option. `python3 REPO/tools/agent_docs.py which --model MODEL` prints the variant.

If the user wants only the skill and no install, ask for the hosts and models. Read `REPO/format/skills.md` and `REPO/variants/` instead of `.agents/format/`, and use a new temporary folder instead of `.agents/skill-sources/`. In place of the last command, save each version as `NAME/SKILL.md` in the skill folder that `REPO/docs/hosts.md` names for its host, with its scripts and references next to it and their new paths in the text. If variants share a folder, save there only the one with the highest `explicitness` in `REPO/registry/models.json`. Put the contract under the report.

2. Read `.agents/format/skills.md` and the source of the procedure. If the skill exists already, run `realpath FOLDER` on its folder. If the folder is in the project but the result is outside it, or a plugin, submodule or lock file names the folder, change nothing, tell the user and stop, because it belongs to something else. Otherwise go to step 3, and if the last row does not fit it, say so under `Open` in the report. For a new skill decide:

| What you found | Do this |
|---|---|
| one rule or fact | write a line in `AGENTS.md` with the skill `write-agent-docs`, then stop |
| a fixed series of commands | write a script and a line under `Commands` in `AGENTS.md`, then stop |
| general advice, a task that happens only once, or no way to check the result | write nothing, tell the user why, then stop |
| a task that comes back, with a source and a result that can be checked | go to step 3 |

3. Choose the name: a verb and an object, such as `write-release-notes`. An existing skill keeps its name. If that is not a verb and an object, or another skill has it too, say so under `Open`. For a new one, run `ls .agents/skill-sources .agents/skills .claude/skills .kent/skills ~/.agents/skills ~/.claude/skills ~/.codex/skills ~/.kent/skills ~/.hermes/skills`. Errors about missing folders are normal. If the name is in the list, choose another one. If `AGENTS.md` does not name the skill yet, add it under `Where to look` with its condition, such as "Tagging a version: skill `write-release-notes`", because Codex shows a model only the names of skills. If there is no `AGENTS.md`, write this line under `Open`.

4. Write `.agents/skill-sources/NAME/contract.md` in this form. The values are an example:

    # Contract: write-release-notes

    **Outcome.** `CHANGELOG.md` has a section for the new tag.
    **Use when** a tag was created. **Not when** the user asks for a commit message.

    ## Must hold
    1. Ask before pushing.

    ## Check
    `npm run lint:changelog` ends without an error.

    ## Required text
    - contains: `npm run lint:changelog`

If the skill is already in `.agents/skill-sources/`, change the contract first, then every version.

An existing skill passes on all its behaviour, limits, scripts and references. Copy its scripts into `scripts/`, its assets into `assets/`, the folder `agents/` as it is, and every other file except `SKILL.md` into `references/`, next to the contract. Write the new paths in the contract and the versions. Copy its frontmatter fields besides `name` and `description` unchanged into every version. If one is `disable-model-invocation: true`, also write "Start this skill only when the user asks for it by name." under Must hold.

Put a fixed series of commands into a script there. In the skill, call a script with its interpreter and its full path, such as `bash .agents/skill-sources/NAME/scripts/build.sh`. Run each command and script once. Write "not run" and the reason next to one that deploys, publishes, deletes, costs money or takes over five minutes.

5. Write the versions, one VARIANT at a time. Read `.agents/format/VARIANT/guide.md` and `.agents/format/VARIANT/SKILL.md`, fill that template from the contract, and save it as `.agents/skill-sources/NAME/VARIANT.md`. Leave out the first two lines of the template, so that the file starts with `---`. Write as that guide says, because another model reads it. If a model should not run this skill, add the line ``No version for `VARIANT`: REASON`` to the contract instead.

6. Only for an existing skill that was not in `.agents/skill-sources/` before: OLD is its old folder. Make both tests.

- Every rule, command and file in OLD is also in `.agents/skill-sources/NAME/`.
- `git ls-files OLD` lists its files, and `git status --short --ignored OLD` prints nothing. Git can then restore it.

If both pass, run `rm -r OLD`, because the generated skill takes its place. If one test fails, keep OLD, tell the user which one failed, and ask. If another skill folder is only a link to OLD, it goes together with OLD: run `rm LINK`, with no slash at the end.

## Finish

Last command: `python3 .agents/tools/sync.py; python3 .agents/tools/check.py`. It is right when it prints `0 error(s)`. Leave errors about `AGENTS.md` and `.agents/models/` as they are, and write under `Open` that the skill `write-agent-docs` has to fix them. If it prints `outside the shared standard`, delete that field from every version, and name it under `Open`. If it was a limit, write it as a sentence under Must hold and in every version. For any other error fix what the line names and run it again, at most five times.

Then use the skill once on a real case. If there is none, or the skill does something that needs approval, write `not tried`. Report in this form:

    Skill: NAME and purpose
    Versions: VARIANT, for each
    Commands run: COMMAND, last line of its output
    Not run: COMMAND and reason, or none
    Tried: the case and result, or not tried, and with which models
    Copies: the folder that `install` printed, or none
    Open: what is unknown or needs the user
