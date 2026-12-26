---
name: write-agent-skill
description: "Write or convert a skill with a version per model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

**Outcome:** `.agents/skill-sources/<skill>/` holds a `contract.md` and a version for each model used in the project, and the host folders are generated from it. If a skill is not justified, the smaller thing that fits exists instead.

**Done when:** `python3 .agents/tools/sync.py` has run, `python3 .agents/tools/check.py` ends with `0 error(s)`, and the skill was used once on a real case or the report says that it was not tried.

Not for a single rule or command. That is a line in `AGENTS.md`, see `write-agent-docs`.

## Limits and approval

- The user's approval is required before you delete an old skill folder, unless git holds it unchanged or a copy exists, because the deletion is final.
- Codex's default sandbox makes `.agents/` read-only, so the scripts end with `write refused`. It also refuses the network access for a clone. The user's approval is required to run such a step outside the sandbox, so ask for it. If the user says no, stop and report it. Do not write the files to another folder.
- Do not run a slow, paid or destructive command just to check it. Mark it "not run" with the reason.
- Nothing else in this skill needs approval.

## Steps

1. Look for `.agents/agent-docs.json`. If it is missing, the format is not installed. Run `python3 REPO/tools/agent_docs.py install --project PATH`. `REPO` is a checkout of `https://github.com/4wl2d/agent-docs-by-model`, cloned into a temporary folder if there is none. `PATH` is the project. After an install, fill the slots in `AGENTS.md` and `.agents/models/` with `write-agent-docs`, because `check.py` counts empty slots as errors. Result: the file exists and lists the variants in use.
2. Read `.agents/format/skills.md` and decide. A new skill is justified if the task comes back, there is a source for the procedure, and the result can be checked. If one is missing, say which smaller form fits, make that, and go to the report. An existing skill that you were asked to convert or change stays a skill. Name a missing condition in the report.
3. Choose the name, a verb and an object. It is unique among project and personal skills, because Codex shows the model only the name.
4. Write or change `contract.md`. For an existing skill, take its behaviour and limits from the old text. Result: it states the outcome, when to use the skill and when not, what must hold, and the check.
5. For each variant that `.agents/agent-docs.json` lists, read `.agents/format/<variant>/guide.md` and the `SKILL.md` template next to it, then write `<variant>.md`. Finish one version before the next. Result: every version reaches the same outcome with the same limits and facts.
6. Run each command in the skill once, or mark it "not run". Put a fixed series of commands into a script and run the script.
7. If the skill replaces an old one, do the part "Converting" below now.
8. Run `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. Fix the source an error names, and run both again.
9. Use the skill once on a real case, or note that it was not tried.

## Converting an existing skill

1. Copy its scripts and references into the source folder. Only `scripts/`, `references/` and `assets/` reach the hosts, so other files go into one of them.
2. Compare the old folder with the sources. Behaviour, limits, scripts and references all have to be there.
3. Delete the old folder before you run `sync.py`, because the script does not overwrite a file it did not write.

## Rules for the text

- Write each version for its model, even if you would not need the detail. For a model that should not run the skill, put ``No version for `variant`: reason`` in the contract.
- Use the wording of the format in these files: its headings, short list items, `condition: file` lines, and limits that say "do not". This applies even where your usual writing style differs.
- Do not edit the folders listed under `generated` in `.agents/agent-docs.json`.

## If something does not fit

| Case | Do this |
|---|---|
| The user's request differs from this file | Follow the request |
| The install finds no sessions to choose from | Run it again with `--variant HOST=VARIANT` for your model and for each other model the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant, and `which --model ID` the variant of another model |
| The user wants the skill and no install | Read the same files in `REPO/format/` and `REPO/variants/`, and skip step 8 |
| The old skill and the code disagree | Go by the code, and report it |
| `sync.py` prints `problem:` and a file | Someone else wrote or changed that file. Carry its content into the sources, delete it under the first limit above, and run `sync.py` again |

## Report

The skill's name and purpose, the versions written, what ran with its result, and what was not tried and with which models.
