---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Result:** `AGENTS.md`, any nested `AGENTS.md` and the notes in `.agents/models/` are true today and follow the format.
**Proof:** `python3 .agents/tools/check.py` ends with `0 error(s)`, and every warning is fixed or explained in the report. An error that step 6 tells you to leave does not count.

End the turn when the proof holds and the report is written, or when only a question to the user is left. If two different fixes for the same error fail, finish the rest and end with the error in the report.

Not for README files and other text for people. A repeatable procedure is a skill; use `write-agent-skill`.

## Limits

- Change agent docs only. If they show that the code or the CI is wrong, report it.
- An existing rule stays unless it is false, duplicate or enforced by a tool. These are not rules of the project, so delete them: a persona, a request for more thinking, general advice such as "write clean code", and a description that repeats the README or the folder names. Each removed line goes into the report with its reason. A line in `CLAUDE.md` about a feature of Claude Code, such as plan mode, stays there word for word, below the marked block. Do not turn it into a rule for every model.
- When you delete a line, delete the heading, introduction or reference that has no content without it.
- If git does not hold a doc as it is now, copy it to a new temporary folder before you change it, and name the copy in the report. When `install` runs, it does this for `AGENTS.md` and `CLAUDE.md` and prints the folder.
- `sync.py` writes the marked blocks in `AGENTS.md` and `CLAUDE.md` and the files under `generated` in `.agents/agent-docs.json`. Do not edit them yourself.
- Do not run a slow, paid or destructive command only to check it.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files somewhere else.

## Steps

Do each step first and describe it afterwards.

1. Run `python3 .agents/tools/check.py`.
   - It prints errors and warnings: they are part of the work.
   - The file or `.agents/agent-docs.json` is missing: the format is not installed. From a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO`, run `python3 REPO/tools/agent_docs.py install --project PATH`. If it finds no sessions to choose from, add `--variant HOST=VARIANT` for your model and each other model the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant. With `--model ID` it prints the variant of another model.
   - The user wants to add a model to an installed project: run the install again with `--variant HOST=VARIANT`. The existing choice stays.
   - The user wants the text without an install: use `REPO/format/` and `REPO/variants/` in place of `.agents/format/`, and skip the two scripts in steps 1 and 6. Put the notes for a model where its host reads them (`REPO/docs/hosts.md`) or into the answer, and finish with the report.
2. Read `.agents/format/docs.md`. It holds the sections, the test each line has to pass, and the limits.
3. Take facts from manifests, CI files, scripts, existing docs and the code. An old doc is a claim to check against these. Run each command that you will list:
   - It works: list it. Failing tests go into the report.
   - It is slow, paid or destructive, or needs something that is missing here: list it with "not run" and the reason.
   - It does not exist: look for the right form in the CI files or the manifest. If there is none, leave it out and report it.
   - The project has no check command yet: write under `Commands` "No check command yet. Add it here with the first test." Keep the line about the report under `Done`. In the model notes, delete the part about the check.
4. Write each text in its place:
   - A fact or rule of the project: `AGENTS.md`, once.
   - Something that only some tasks need: an existing doc, with a line under `Where to look`. During a rollout: `AGENTS.md`, and the report suggests the move.
   - How one model should work here: `.agents/models/<variant>.md`.
   - A rule that neither the project nor the user states: nowhere. Do not make one up. Only a slot in the notes that asks for a decision is different, see step 5.
5. For each model whose notes change, read `.agents/format/<variant>/guide.md` and start from the `model-notes.md` next to it. `.agents/agent-docs.json` lists the variants in use. Write for that model, because what helps you may be wrong for it. If a slot asks for a decision that the project has not made, such as when a new test is needed, fill it with the smallest usual answer and name it in the report as your choice, for the user to confirm.
6. Run `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`.
   - `0 error(s)`: fix each warning or note why it stays.
   - `problem:`: the line names a link, or a file that someone else wrote or changed. Carry its content into `AGENTS.md`, the notes in `.agents/models/` or `.agents/skill-sources/`. Delete it only if git can bring it back or the user agrees, then run both again. With a link, delete only the link, and only if the line says `delete the link`; otherwise ask first.
   - `no version for` a model in one of the project's own skills: leave the error and report it as work for `write-agent-skill`.
   - Other errors: fix the files they name and run both again.

The file is finished when it has the narrow check for one module, the actions that need approval, and the facts that surprise someone who has read the code. Leave out sections that would be empty, except `Commands` and `Done`.

## Report

What changed and why, each command with its result, which commands are marked "not run", which lines were removed, which answers in the notes are your choice, and the last line of `check.py`.
