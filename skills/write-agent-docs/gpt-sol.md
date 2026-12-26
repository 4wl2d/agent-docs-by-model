---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Outcome:** `AGENTS.md`, any nested `AGENTS.md` and the notes in `.agents/models/` are true today and follow the format.

**Done when:** `python3 .agents/tools/sync.py` has run, `python3 .agents/tools/check.py` ends with `0 error(s)`, and each warning is fixed or explained in the report. An error that this file tells you to leave does not count.

Not for README files and other text for people. A repeatable procedure is a skill, see `write-agent-skill`.

## Limits and approval

- Change agent docs only. This needs no approval except where this file says so. Code, CI and settings are outside this skill.
- Do not run a slow, paid or destructive command just to check it. Write "not run" and the reason next to it.
- If git does not hold a doc as it is now, copy it to a new temporary folder before you change it. When `install` runs, it does this for `AGENTS.md` and `CLAUDE.md` and prints the folder. The report names the copies.
- Codex's default sandbox refuses writes to `.agents/`. The user's approval is required to run such a step outside the sandbox, so ask for it. If the approval is refused, stop and report it. Do not write the files to another folder.

## Steps

1. Look for `.agents/agent-docs.json`. If it is missing, the format is not installed. Run `python3 REPO/tools/agent_docs.py install --project PATH`. `REPO` is a checkout of `https://github.com/4wl2d/agent-docs-by-model`, cloned into a temporary folder if there is none. `PATH` is the project. If the install finds no sessions to choose from, add `--variant HOST=VARIANT` for your model and each other model the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant. With `--model ID` it prints the variant of another model. To add a model to an installed project, run the install again with `--variant HOST=VARIANT`. The existing choice stays. Result: the file exists and lists the variants in use.
2. Read `.agents/format/docs.md`. It gives the sections, the test each line has to pass, and the limits.
3. Collect the facts from manifests, CI files, scripts and the code. Old docs are claims to check against these. Run each command you will list. Result: every fact has a source, and every command has an outcome or "not run" with the reason.
4. Write `AGENTS.md`, and the `AGENTS.md` of a subfolder where something differs there. Start with the narrow check for one module, the actions that need the user's approval, and the facts that surprise someone who has read the code. If the project requires a new test for some changes, say for which. Leave out a section that would be empty, except `Commands` and `Done`.
5. For each model whose notes change, read `.agents/format/<variant>/guide.md`, then write `.agents/models/<variant>.md` from the `model-notes.md` next to the guide. If a slot asks for a fact that this project does not have, delete its line. Write what that guide asks for, even if you would not need it.
6. Run `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. Fix the source text an error names, and run both again.

For a change of one line where the format is installed, read the format, and the guide if the line is in the notes. Then change the line, run its command if it has one, and go to step 6.

## Rules for the text

- A project fact or rule is written once, in `AGENTS.md`. Notes say only how that model should work here. What only some tasks need goes into an existing doc, with a line under `Where to look`. During a rollout it stays in `AGENTS.md`, and the report suggests the move.
- Do not make up a rule. What neither the project nor the user says does not go into `AGENTS.md`.
- An existing rule stays unless it is false, duplicate or enforced by a tool. These are not rules of the project, so take them out: a persona, a request for more thinking, general advice such as "write clean code", and a description that repeats the README or the folder names. The report names each removed line with its reason. A line in `CLAUDE.md` about a feature of Claude Code, such as plan mode, stays there word for word, below the marked block. Do not turn it into a rule for every model.
- A deleted line takes with it the heading, introduction or reference that has no content without it.
- Use the wording of the format in these files: its headings, short list items, `condition: file` lines, and limits that say "do not". This applies even where your usual writing style differs.
- Do not edit text that `sync.py` writes: the marked blocks in `AGENTS.md` and `CLAUDE.md`, and the files under `generated` in `.agents/agent-docs.json`.

## If something does not fit

| Case | Do this |
|---|---|
| The user's request differs from this file | Follow the request |
| The user wants the text and no install | Read the same files in `REPO/format/` and `REPO/variants/`, and skip step 6. Put the notes for a model where its host reads them (`REPO/docs/hosts.md`), or into the answer |
| The project has no check command yet | Write under `Commands` "No check command yet. Add it here with the first test." Keep the line about the report under `Done`. Leave the part about the check out of the notes |
| A slot in the notes asks for a decision that the project has not made, such as when a new test is needed | Write the smallest usual answer there. Name it in the report as your choice, for the user to confirm |
| A doc and the code disagree | Go by the code, correct the doc, report it |
| Two rules disagree and the code does not settle it | Keep both, and ask in the report which one holds |
| The code or the CI is wrong | Leave it and report it |
| `check.py` says that one of the project's own skills has no version for a model | Leave the error and report it as work for `write-agent-skill` |
| `sync.py` prints `problem:` | The line names a link, or a file that someone else wrote or changed. Carry its content into `AGENTS.md`, the model notes or `.agents/skill-sources/`. Delete it if git can bring it back. If git cannot, the user's approval is required first. With a link, delete only the link, and only if the line says `delete the link`; otherwise the user's approval is required. Then run `sync.py` again |

## Report

What changed and why, which commands ran with their result, which are marked "not run", which lines were removed, which answers in the notes are your choice, and any warning that is left with its reason.
