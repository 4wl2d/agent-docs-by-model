---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Result:** `AGENTS.md`, any nested `AGENTS.md` and the notes in `.agents/models/` are true today and follow the format.

**Proof:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py` ends with `0 error(s)`, and you have fixed or can explain every warning. An error that Limits tells you to leave does not count. The work is finished when the proof holds and no line in the docs is one you know to be false.

Not for README files and other text for people. A repeatable procedure is a skill; use `write-agent-skill`.

## Before you write

- If the project has no `.agents/agent-docs.json`, the format is not installed. From a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO`, run `python3 REPO/tools/agent_docs.py install --project PATH`. If it finds no sessions to choose from, add `--variant HOST=VARIANT` for your model and any others the user names (`agent_docs.py which --model ID` prints the variant). To add a model to an installed project, run the install again with `--variant HOST=VARIANT`; the existing choice stays.
- If the user wants the text without an install, read the same files in `REPO/format/` and `REPO/variants/` and skip the proof. The notes for a model then go where its host reads them (`REPO/docs/hosts.md`), or into the answer.
- Read `.agents/format/docs.md`. It holds the sections, the test each line has to pass, and the limits.
- `.agents/agent-docs.json` lists the variants in use. Before writing the notes for one, read its `.agents/format/<variant>/guide.md` and start from the `model-notes.md` next to it. Write for that model. What helps you may be wrong for it.

## Limits

- Change agent docs only. If they show that the code or the CI is wrong, report it and go on. Do the same if `check.py` says that one of the project's own skills has no version for a model: leave the error, because it is work for `write-agent-skill`.
- Project facts and rules live in `AGENTS.md`, once. Notes say only how one model should work here. What only some tasks need goes into an existing doc, with a line under `Where to look`. During a rollout other docs are not covered; keep the text in `AGENTS.md` and suggest the move in the report.
- Existing rules stay, except those that are false, duplicate or enforced by a tool. A persona, a request for more thinking, general advice such as "write clean code" and a description that repeats the README or the folder names are not rules of the project, so take them out. Each removed line goes into the report with its reason. A line in `CLAUDE.md` about a feature of Claude Code, such as plan mode, stays there word for word, below the marked block, because the other hosts do not have that feature or work differently.
- A deleted line takes with it the heading, introduction or reference that has no content without it.
- If git does not hold a doc as it is now, copy it to a new temporary folder before you change it. When `install` runs, it does this for `AGENTS.md` and `CLAUDE.md` and prints the folder. The report names the copies.
- Before adding a caution, look for one on the same subject and change that one. Cautions that pile up make some models ask for approval they do not need.
- An entry under `Ask first` names one action and its effect. If a routine step looks similar, say there that it needs no approval.
- If a write is refused, ask for approval to run that step outside the sandbox. Files put anywhere else are not loaded.
- A `problem:` line of `sync.py` names a link, or a file that someone else wrote or changed. Carry its content into `AGENTS.md`, the model notes or `.agents/skill-sources/`, delete it if git can bring it back, and sync again. If git cannot, ask before you delete it. With a link, delete only the link, and only if the line says `delete the link`; otherwise ask first.
- Generated text is written by the scripts, so leave it alone: the marked blocks in `AGENTS.md` and `CLAUDE.md`, and the files under `generated` in `.agents/agent-docs.json`.

## Evidence

Take facts from manifests, CI files, scripts, existing docs and the code, and treat old docs as claims to check against these. Do not make up a rule: what neither the project nor the user says does not go into `AGENTS.md`. If a slot in the model notes asks for a decision that the project has not made, such as when a new test is needed, fill it with the smallest usual answer and go on. The report names it as your choice, for the user to confirm.

Run each command you list; this needs no approval unless the command is slow, paid or destructive. Such a command, or one that cannot run here, is listed with "not run" and the reason. If the project has no check command yet, `Commands` says "No check command yet. Add it here with the first test.", `Done` keeps the line about the report, and the model notes lose their part about the check. One failing command is not a reason to stop: find out whether the command, the environment or the doc is wrong, and write down what is true.

The most useful lines are the narrow check for one module, actions that need the user's approval, and facts that surprise someone who has read the code. A short file that has these is finished; do not fill sections for the sake of it.

## Report

What changed and why, which commands ran with their result, which are marked "not run", which lines were removed, and which answers in the notes are your choice.
