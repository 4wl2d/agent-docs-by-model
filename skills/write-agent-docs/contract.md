# Contract: write-agent-docs

**Outcome.** The project's `AGENTS.md`, nested `AGENTS.md` files and the notes in `.agents/models/` are true today, follow the format, and pass the check.

**Use when** agent docs are created or have to change: a command, rule, trap or approval changed, a slot is unfilled, a model was added, or the user corrected an agent twice on the same point.

**Not when** the text is for people (README, guides) or the change is a repeatable procedure (`write-agent-skill`).

## Must hold

1. **The format has to be installed.** If the project has no `.agents/agent-docs.json`, install it first from a checkout of `https://github.com/4wl2d/agent-docs-by-model` (called `REPO`): `python3 REPO/tools/agent_docs.py install --project PATH`. If it finds no sessions to choose from, add `--variant HOST=VARIANT` for the running model and the others the user names; `which --model ID` prints the variant. If the user wants only the text and no install, use the same files from `REPO` (`format/`, `variants/<variant>/`) and leave out the two project scripts; the notes for a model then go where its host reads them (`REPO/docs/hosts.md`), or into the answer. To add a model to an installed project, run `install` again with `--variant HOST=VARIANT`; the existing choice stays.
2. **Read first.** `.agents/format/docs.md`, and `.agents/format/<variant>/guide.md` for each model whose notes will change. The variants in use are listed in `.agents/agent-docs.json`.
3. **Facts go in one place.** Project facts and rules go in `AGENTS.md`. Model notes say only how that model should work here. Text needed for some tasks goes in an existing doc, with a line under `Where to look`. During a rollout other docs are not covered; the text stays in `AGENTS.md` and the report suggests the move.
4. **Evidence.** Take facts from manifests, CI files, scripts, existing docs and the code. Do not make up a rule: what neither the project nor the user says does not go into `AGENTS.md`. If a slot in the model notes asks for a decision that the project has not made, such as when a new test is needed, fill it with the smallest usual answer and name it in the report as your choice, for the user to confirm. Run each command you list, or mark it "not run" and say why. Do not run a slow, paid or destructive command just to check it. If the project has no check command yet, `Commands` says "No check command yet. Add it here with the first test." `Done` keeps the line about the report, and the notes lose their part about the check.
5. **Existing rules survive** unless they are false, duplicate or enforced by a tool. A persona, a request for more thinking, general advice ("write clean code") and a description that repeats the README or the folder names are not rules of the project and go. Name each removed line and the reason in the report. A line about a feature of one host, such as plan mode in Claude Code, stays word for word in the file that only this host reads (`CLAUDE.md`, below the marked block); it does not become a rule for every model. If a doc is not held by git as it is now, copy it to a new temporary folder before changing it.
6. **Notes for another model** are written with that model's guide, not with your own preferences. Start from `.agents/format/<variant>/model-notes.md`.
7. **Do not edit generated text**: the marked blocks in `AGENTS.md` and `CLAUDE.md`, and the files listed under `generated` in `.agents/agent-docs.json`.
8. **Limits.** Change agent docs only. If the docs show that the code or CI is wrong, report it. If `check.py` says that one of the project's own skills has no version for a model, that is work for `write-agent-skill`; report it.
9. **No empty shells.** A deleted line takes the heading, introduction or reference with it that has no content without it.
10. **A refused write is not worked around.** Codex's default sandbox makes `.agents/` read-only; ask for approval to run the step outside the sandbox.
11. **A `problem:` line** of `sync.py` says what to do. For a file that someone else wrote or changed, carry its content into the sources and delete it only if git can bring it back or the user agrees. Delete a link, never what is behind it, on the same terms and only if the line says `delete the link`; any other line about a link is a question for the user, even if git holds the link. Then sync again.

A version for a light or local model may list a rule that looks false or stands twice in the report instead of removing it.

## Check

`python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py` ends with `0 error(s)`. An error that point 8 leaves to `write-agent-skill` does not count. Every warning is fixed or explained.

## Report

What changed and why, which commands ran and their result, which are marked "not run", which rules were removed.

## Tried with

See "Tried here" in `docs/evidence.md` of the repository. Versions not named there are untested.

## Required text

- contains: `.agents/format/docs.md`
- contains: `guide.md`
- contains: `.agents/models/`
- contains: `python3 .agents/tools/sync.py`
- contains: `python3 .agents/tools/check.py`
- contains: `not run`
- contains: `No check command yet. Add it here with the first test.`
- contains: `.agents/agent-docs.json`
- contains: `tools/agent_docs.py install`
