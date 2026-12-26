---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Result:** `AGENTS.md`, any nested `AGENTS.md` and the notes in `.agents/models/` are true today and follow the format.

**Done when:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py` ends with `0 error(s)`, every warning is fixed or explained in the report, and the report is written. An error that "If something goes wrong" tells you to leave does not count.

Not for README files and other text for people. A repeatable procedure is a skill; use `write-agent-skill`.

## Limits

- Change agent docs only. If they show that the code or the CI is wrong, report it.
- Existing rules stay unless they are false, duplicate or enforced by a tool. Reword or move a true line only where the format asks for it. These are not rules of the project and go: a persona, a request for more thinking, general advice such as "write clean code", and a description that repeats the README or the folder names. Each removed line goes into the report with its reason. A line in `CLAUDE.md` about a feature of Claude Code, such as plan mode, stays there word for word, below the marked block. Do not turn it into a rule for every model.
- A deleted line takes with it the heading, introduction or reference that has no content without it.
- If git does not hold a doc as it is now, copy it to a new temporary folder before you change it. When `install` runs, it does this for `AGENTS.md` and `CLAUDE.md` and prints the folder.
- Do not edit generated text: the marked blocks in `AGENTS.md` and `CLAUDE.md`, and the files under `generated` in `.agents/agent-docs.json`.
- Do not run a slow, paid or destructive command just to check it. Write "not run" next to it with the reason.

Do not make up a fact or a rule. If neither the project nor the user settles a new detail, leave it out of `AGENTS.md` and name it in the report, because every later session would take a guess for a fact. An existing rule that you can neither confirm nor refute stays, and goes into the report.

## Steps

1. Look for `.agents/agent-docs.json`. If it is missing, the format is not installed. From a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO`, run `python3 REPO/tools/agent_docs.py install --project PATH`. If it finds no sessions to choose from, add `--variant HOST=VARIANT` for your model and each other model the user names. `python3 REPO/tools/agent_docs.py which --model ID` prints the variant. To add a model to an installed project, run the install again with `--variant HOST=VARIANT`; the existing choice stays. If the user wants only the text and no install, read the same files in `REPO/format/` and `REPO/variants/`, leave out step 6, and put the notes for a model where its host reads them (`REPO/docs/hosts.md`) or into the answer.
2. Read `.agents/format/docs.md`. It holds the sections, the test each line has to pass, and the limits.
3. Collect facts from manifests, CI files, scripts, existing docs and the code. Old docs are claims to check against the rest. Run each command you want to list.
4. Write `AGENTS.md`. Project facts and rules go here, once. Text that only some tasks need goes into an existing doc, with a line under `Where to look`. During a rollout it stays in `AGENTS.md`, and the report suggests the move. What differs in one folder goes into the `AGENTS.md` of that folder. The most useful lines are the narrow check for one module, actions that need the user's approval, and facts that surprise someone who has read the code. Leave out a section that would be empty; `Commands` and `Done` are required. If the project has no check command yet, write under `Commands`: "No check command yet. Add it here with the first test." The line about the report stays under `Done`.
5. Write the notes for each variant listed in `.agents/agent-docs.json` that is new, has unfilled slots or has to change. First read its `.agents/format/<variant>/guide.md`, then start from the `model-notes.md` next to it. Delete a line whose slot asks for a fact that this project does not have, and the whole part about the check if there is no check command. If a slot asks for a decision that the project has not made, such as when a new test is needed, fill it with the smallest usual answer and name it in the report as your choice, for the user to confirm. Notes say only how that model should work here. Follow the guide even where you would want something else, because another model reads the result.
6. Run the two scripts from "Done when". Fix the errors and run both again.

## If something goes wrong

- A command you want to list fails: find out whether the command, the environment or the old doc is wrong. List the command that works. If none does, write "not run" with the reason.
- A write is refused: ask for approval to run that step outside the sandbox. Do not write the files somewhere else.
- `sync.py` prints `problem:`: the line names a link, or a file that someone else wrote or changed. Carry its content into `AGENTS.md`, the model notes or `.agents/skill-sources/`. Delete it only if git can bring it back or the user agrees, and run `sync.py` again. With a link, delete only the link, and only if the line says `delete the link`; otherwise ask first.
- `check.py` says that one of the project's own skills has no version for a model: leave the error and report it. It is work for `write-agent-skill`.

## Report

- What changed and why, with full paths.
- Which commands ran, with their result, and which are marked "not run".
- Which lines were removed, with the reason, and the folder of each copy.
- What you assumed, chose or could not settle, and problems in the code or CI that you left alone.
