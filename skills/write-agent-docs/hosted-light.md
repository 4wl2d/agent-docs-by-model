---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Result:** `AGENTS.md`, any nested `AGENTS.md` and the notes in `.agents/models/` are true today and follow the format.
**Check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. It passes when the last line starts with `0 error(s)`.

Not for README files and other text for people. A procedure with several steps is a skill. For that, use `write-agent-skill`.

## Limits

- Change agent docs only. If the code or the CI is wrong, report it and leave it.
- Write only what you read in a project file, saw in the output of a command or were told by the user. Do not make up a rule, command, path or value. Only a slot in the notes that asks for a decision is different, see step 6.
- Keep the existing rules. Remove a rule only if it is false, a duplicate, or enforced by a tool. If you cannot tell, keep it. These are not rules of the project, so delete them: a persona such as "you are a senior engineer", a request for more thinking, general advice such as "write clean code", and a description that repeats the README or the folder names. Report each removed line with the reason. A line in `CLAUDE.md` about a feature of Claude Code, such as plan mode, stays there word for word, below the marked block. Do not turn it into a rule for every model.
- When you delete a line, also delete the heading, introduction or reference that has no content without it.
- Do not run a command that is slow (over about five minutes), costs money, or changes or deletes data just to check it.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files to another folder.
- Do not edit the text between the `agent-docs:begin` and `agent-docs:end` markers, or the files listed under `generated` in `.agents/agent-docs.json`. `sync.py` writes them.

## Steps

Run every command in the root folder of the project. `git rev-parse --show-toplevel` prints it.

1. **Look for `.agents/agent-docs.json`.**
   - It exists, and no model has to be added: go to step 2.
   - It exists, and the user wants to add a model: clone the repository and run the install as in the next line, with `--variant HOST=VARIANT` for that model. The existing choice stays.
   - It is missing: clone `https://github.com/4wl2d/agent-docs-by-model` into a new temporary folder, called `REPO` here. Run `python3 REPO/tools/agent_docs.py install --project PATH`, where `PATH` is the project folder. If the output asks for `--variant HOST=VARIANT`, run the install again with that option for your model, and for each other model the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant. With `--model MODEL` it prints the variant of another model. If it cannot identify your model, ask the user which host and model they use.
   - It is missing and the user wants only the text, without an install: clone it too, read `REPO/format/docs.md` and `REPO/variants/<variant>/` where a step names `.agents/format/`, and skip steps 3 and 7. Put the notes for a model where its host reads them (`REPO/docs/hosts.md`), or into the answer. `python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants and writes nothing. If it prints `no sessions here`, take your own variant and that of each other model the user names.
2. **Read `.agents/format/docs.md`.** It has the sections, their order and the limits. Before you change a doc, run `git status --short --ignored FILE` for it. If it prints anything, including an error, copy the doc to a new temporary folder first; `mktemp -d` makes one. If you ran `install` in this session, skip this for every file it wrote: it copied `AGENTS.md` and `CLAUDE.md` if that was needed and printed the folder.
3. **Run `python3 .agents/tools/check.py`.** Each error is something to fix. Add what the user asked for.
4. **Collect the facts.** Read the CI files, then the manifests and scripts, then the existing docs, then the code. Run each command that you will list, and decide:
   - It works: list it.
   - It works, but tests fail: list it and report the failure.
   - It is slow, costs money, changes data, or needs something that is missing here: list it with "not run" and the reason next to it.
   - It does not exist: take the right one from the CI files. If there is none, leave it out and report it.
   - The project has no check command at all: write under `Commands` "No check command yet. Add it here with the first test." Under `Done`: nothing about a check, and at least the line "The report says what changed, which commands ran with their result, and what was not checked."
5. **Write each fact in one place.**
   - True for the whole project: `AGENTS.md`.
   - True in one folder only: `AGENTS.md` in that folder, and a line under `Where to look` in the root file.
   - Needed for some tasks only: an existing doc, and a line under `Where to look`. If `roll-out-agent-docs` sent you here: `AGENTS.md`, and suggest the move in the report.
   - A project fact in `CLAUDE.md`: move it to `AGENTS.md`.
   - Plain from the code or the README, or enforced by a tool: leave it out.
   - A script that deploys, publishes, migrates or deletes data: name it under `Ask first` with its effect. If no doc asked for that before, say so in the report.
6. **Fill the model notes.** `.agents/agent-docs.json` lists the variants. For each one whose notes have to change, read `.agents/format/<variant>/guide.md`, then edit `.agents/models/<variant>.md`. If the file is missing, start from the `model-notes.md` next to the guide.
   - Fill the slots in double braces. If a slot asks for a fact that the project does not have, delete the line. If there is no check command, delete all lines about the check.
   - If a slot asks for a decision that the project has not made, such as when a new test is needed, write the smallest usual answer, such as "you fix a bug". Write it only in the notes, not in `AGENTS.md`, and name it in the report as your choice, for the user to confirm.
   - Keep the other lines. They were written for that model, even if you would work differently.
   - Put no project facts there except the commands that a slot asks for, written as in `AGENTS.md`.
7. **Run the check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`.
   - `unfilled slot`: fill every slot in that file as in step 6, and run the check again.
   - `is empty`: delete that heading. `Commands` and `Done` have to stay, so fill them as in step 4.
   - `is out of date`: run `sync.py` again.
   - `no version for`: leave it and report it. It is work for `write-agent-skill`.
   - `problem:` or `error: sync:` with a file or link that exists: copy what is new in it into `AGENTS.md`, the model notes or `.agents/skill-sources/`. If `git status --short --ignored FILE` prints nothing, delete it; with a link, only the link. Otherwise ask the user before you delete it. Run the check again.
   - Another error: fix what the line names. If the same error is there after two tries, stop and report it.
   - A warning: do what the line says, or explain it in the report.

Finished when the check passes, or shows only errors that step 7 sends to the report, and every item from step 3 is done or in the report.

## Report

- Changed: each file, what and why, and the folder of its copy if you made one
- Commands that ran: each with its result
- Marked "not run": each with the reason
- Lines removed: each with the reason, or "none"
- Your choices: each answer you chose for a slot, or "none"
- Wrong in the code or CI: what you saw, or "nothing"
- Check: the last line of `check.py`
