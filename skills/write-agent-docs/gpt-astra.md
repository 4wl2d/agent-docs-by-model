---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Outcome:** `AGENTS.md`, any nested `AGENTS.md` and the notes in `.agents/models/` are true today and follow the format.

**Complete when:** `python3 .agents/tools/sync.py` has run, `python3 .agents/tools/check.py` ends with `0 error(s)`, and every warning is fixed or explained in the report. An error that this file tells you to leave does not count.

The user's request wins over this file. README files and other text for people are not agent docs. A repeatable procedure belongs in a skill, see `write-agent-skill`.

## Sources

- Before writing: `.agents/format/docs.md`. It holds the sections, the test each line has to pass, and the limits.
- Before writing the notes for a model: `.agents/format/<variant>/guide.md`. Start from the `model-notes.md` next to it. `.agents/agent-docs.json` lists the variants in use.
- If `.agents/agent-docs.json` is missing, the format is not installed. Run `python3 REPO/tools/agent_docs.py install --project PATH`, where `REPO` is a checkout of `https://github.com/4wl2d/agent-docs-by-model`, cloned into a temporary folder if there is none. If the install finds no sessions to choose from, add `--variant HOST=VARIANT` for your model and any others the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant. With `--model ID` it prints the variant of another model. To add a model to an installed project, run the install again with `--variant HOST=VARIANT`. The existing choice stays.
- If the user wants the text without an install, read the same files in `REPO/format/` and `REPO/variants/`, and leave out the two project scripts. The notes for a model then go where its host reads them (`REPO/docs/hosts.md`), or into the answer.

## Required

- Change agent docs only. If they show that the code or the CI is wrong, report it. If `check.py` says that one of the project's own skills has no version for a model, leave that error and report it as work for `write-agent-skill`.
- Write a project fact or rule once, in `AGENTS.md`. Notes say only how that model should work here. What only some tasks need goes into an existing doc, with a line under `Where to look`. During a rollout other docs are not covered: keep the text in `AGENTS.md` and suggest the move in the report.
- Do not make up a rule for `AGENTS.md`, because every model here would follow it. A rule comes from the project or the user. If a slot in the model notes asks for a decision that the project has not made, such as when a new test is needed, write the smallest usual answer into the notes and name it in the report as your choice, for the user to confirm.
- Keep an existing rule unless it is false, duplicate or enforced by a tool. These are not rules of the project, so take them out: a persona, a request for more thinking, general advice such as "write clean code", and a description that repeats the README or the folder names. Name each removed line with its reason in the report, because the loss is hard to notice later. A line in `CLAUDE.md` about a feature of Claude Code, such as plan mode, stays there word for word, below the marked block, because the other hosts do not have that feature or work differently.
- With a deleted line, delete the heading, introduction or reference that has no content without it.
- If git does not hold a doc as it is now, copy it to a new temporary folder before you change it, because nobody could restore the user's text otherwise. When `install` runs, it does this for `AGENTS.md` and `CLAUDE.md` and prints the folder. Name the copies in the report.
- Run each command you list, or write "not run" and the reason next to it. Do not run a slow, paid or destructive command just to check it, and do not replace it with another that has the same effect.
- If the project has no check command yet, write under `Commands` "No check command yet. Add it here with the first test." Keep the line about the report under `Done`, and leave the part about the check out of the notes.
- Leave the marked blocks in `AGENTS.md` and `CLAUDE.md` alone, and the files under `generated` in `.agents/agent-docs.json`. `sync.py` writes them again. If the check reports an error, fix the source text, not the check.
- A `problem:` line of `sync.py` names a link, or a file that someone else wrote or changed. Carry its content into `AGENTS.md`, the model notes or `.agents/skill-sources/`. Delete it only if git can bring it back or the user agrees, because it would be lost otherwise. Then sync again. With a link, delete only the link, and only if the line says `delete the link`; otherwise ask first.
- Write for the model that will read the notes. It may need steps that you would leave out.
- Use the wording of the format in these files: its headings, `condition: file` lines, and limits that say "do not". Your usual writing style applies to the report.

Codex's default sandbox makes `.agents/` read-only. Ask for approval to run a step that writes there outside the sandbox. If the approval is refused, stop and report it. Do not write the files to another folder, because no host loads them from there.

## Judgement

Take facts from manifests, CI files, scripts and the code. Old docs are claims to check against these.

The lines worth most are the narrow check for one module, actions that need the user's approval, and facts that surprise someone who has read the code. A short file that has these is finished.

## Report

What changed and why, which commands ran with their result, which are marked "not run", which lines were removed, and which answers in the notes are your choice.
