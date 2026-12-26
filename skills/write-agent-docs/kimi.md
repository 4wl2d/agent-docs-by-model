---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots or no longer match the code, or an agent was corrected twice on one point. Not for README files or code comments."
---

# Write agent docs

**Result:** `AGENTS.md`, any nested `AGENTS.md` and the notes in `.agents/models/` are true today and follow the format.
**Proof:** `python3 .agents/tools/check.py`. Expected: the last line starts with `0 error(s)`, and every warning is fixed or explained in the report. An error that step 7 tells you to leave does not count.

For a repeatable procedure use `write-agent-skill`.

## Scope

- Change only the `AGENTS.md` files, `.agents/models/`, `CLAUDE.md` outside its marked block, and, except during a rollout, an existing doc that takes in text from `AGENTS.md`. Step 7 names one more case, a `problem:` line.
- Do not change code, CI files or README files. If they are wrong, report it.
- Do not edit the marked blocks in `AGENTS.md` and `CLAUDE.md`, or the files under `generated` in `.agents/agent-docs.json`. A script writes them.
- Do not make up a rule. What neither the project nor the user says does not go into `AGENTS.md`.
- Keep every existing rule unless it is false, duplicate or enforced by a tool. If the code does not tell you whether a rule is still true, keep it and list it as a question in the report.
- These are not rules of the project, so delete them: a persona, a request for more thinking, general advice such as "write clean code", and a description that repeats the README or the folder names. A line in `CLAUDE.md` about a feature of Claude Code, such as plan mode, stays there word for word, below the marked block. Do not turn it into a rule for every model.
- With a deleted line, delete the heading, introduction or reference that has no content without it.
- Do not run a slow, paid or destructive command just to check it.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files somewhere else.
- If the request names no file, it means the `AGENTS.md` and the model notes of the current project. If something else is unclear and would change the result, stop and ask.

## Checklist

Do every step, in this order. A step is done when you have seen its result.

1. Look for `.agents/agent-docs.json`. Result: it exists and lists the variants in use.
   If it is missing, get a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO`, and run `python3 REPO/tools/agent_docs.py install --project PATH`. If it finds no sessions to choose from, add `--variant HOST=VARIANT` for your model and each other model the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant. With `--model ID` it prints the variant of another model.
   To add a model to an installed project, run the install again with `--variant HOST=VARIANT`. The existing choice stays.
   If the user wants the text without an install, read `REPO/format/` and `REPO/variants/` in place of `.agents/format/`, and skip step 7. Put the notes for a model where its host reads them (`REPO/docs/hosts.md`), or into the answer.
2. Read `.agents/format/docs.md` and the current agent docs. If git does not hold a doc as it is now, copy it to a new temporary folder before you change it. When `install` runs, it does this for `AGENTS.md` and `CLAUDE.md` and prints the folder. Result: a list of what is wrong, missing or unfilled, and the folder of each copy.
3. Collect the facts for this list from manifests, CI files, scripts, existing docs and the code. Result: each fact has a file it comes from.
4. Run each command that the docs will list. Result: each one works, or is marked "not run" with the reason. Keep a command whose tests fail and report the failure. Leave out one that does not exist and report it. If the project has no check command yet, write under `Commands` "No check command yet. Add it here with the first test." and keep the line about the report under `Done`. In step 6, delete the part about the check from the notes.
5. Write project facts and rules into `AGENTS.md`, each in one place. Move text that only some tasks need into an existing doc, with a line under `Where to look`; during a rollout leave it and suggest the move in the report. Result: every item from step 2 is settled, and no section is empty.
6. For each model whose notes change, read `.agents/format/<variant>/guide.md` and start from the `model-notes.md` next to it. Follow that guide, not what would suit you. If a slot asks for a decision that the project has not made, such as when a new test is needed, fill it with the smallest usual answer and name it in the report as your choice, for the user to confirm. Result: `.agents/models/<variant>.md` says only how that model should work here and repeats no project fact except the check commands.
7. Run `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. Result: `0 error(s)`. Fix each warning or note why it stays.
   A `problem:` line names a link, or a file that someone else wrote or changed. Carry its content into `AGENTS.md`, the model notes or `.agents/skill-sources/`. Delete it if git can bring it back, and ask first if git cannot. Then run both again. With a link, delete only the link, and only if the line says `delete the link`; otherwise ask first.
   If one of the project's own skills has `no version for` a model, leave that error and report it as work for `write-agent-skill`.
8. Read this list again. Result: every step has its result, and `git status --short` shows no new change outside the scope above, apart from what `install` and `sync.py` wrote.

If `check.py` still shows the same error after three attempts to fix it, stop and report the error.

## Report

- What changed and why, which lines were removed with the reason, and the folder of each copy.
- Each command that ran with its result, and each one marked "not run".
- The last line of `check.py`, the answers in the notes that are your choice, and open questions.
