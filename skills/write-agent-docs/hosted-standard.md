---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Result:** `AGENTS.md`, any nested `AGENTS.md` and the notes in `.agents/models/` are true today and follow the format.

**Finished when:** `python3 .agents/tools/sync.py` ran, then `python3 .agents/tools/check.py` ends with `0 error(s)`, every warning is fixed or explained, and the report is written.

Not for README files and other text for people. A repeatable procedure is a skill; use `write-agent-skill`.

## Limits

- Change agent docs only. If they show that the code or the CI is wrong, put that in the report.
- Do not run a slow, paid or destructive command just to check it. Write "not run" next to it, with the reason.
- Do not edit generated text: the marked blocks in `AGENTS.md` and `CLAUDE.md`, and the files listed under `generated` in `.agents/agent-docs.json`.
- Keep every existing rule, unless it is false, a duplicate, or enforced by a tool. Name each removed rule and the reason in the report.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files somewhere else.

## Steps

1. **Check that the format is installed.** Look for `.agents/agent-docs.json` in the project.
   - It is there: go on.
   - It is missing: get a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO` here, and run `python3 REPO/tools/agent_docs.py install --project PATH`. If it prints `no recent sessions to choose from`, run it again with `--variant HOST=VARIANT` for your model and each other model the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant. With `--model ID` it prints the variant of another model.
   - The user wants only the text and no install: read the same files in `REPO/format/` and `REPO/variants/<variant>/`, and leave out step 6.
2. **Read the format:** `.agents/format/docs.md`. It holds the sections, the test each line has to pass, and the limits.
3. **Collect facts** from manifests, CI files, scripts, existing docs and the code. An old doc is a claim; check it against the code. Look first for the check of a single module, the actions that need the user's approval, and what would surprise someone who has read the code. Run each command you want to list.
4. **Write `AGENTS.md`.** Put each fact where it belongs, once:
   - A fact or rule for every task: `AGENTS.md`, in the section the format names.
   - A fact for some tasks only: an existing doc, with a line under `Where to look` that names the condition and the file. During a rollout: `AGENTS.md`, and suggest the move in the report.
   - What differs in one folder: the `AGENTS.md` in that folder, listed under `Where to look`.
   - How one model should work here: the notes of that model (step 5).

   Leave out a section that would be empty, except `Commands` and `Done`. A short file with true commands is finished.
5. **Write the notes for each model.** `.agents/agent-docs.json` lists the variants under `variants`. For each one whose notes have to change:
   - Read `.agents/format/<variant>/guide.md`.
   - Start from `.agents/format/<variant>/model-notes.md` and write `.agents/models/<variant>.md`.
   - Follow the guide, also where you would prefer something else for yourself.
   - Fill every slot in double braces, or delete its line. Repeat no project fact except the check commands, and do not loosen anything under `Ask first`.
6. **Check.** Run `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. Fix each error and run both again. If the same error is still there after three different fixes, stop and report it. Fix each warning, or explain it in the report.

To change one rule or command in an installed project: do step 2, check the new text against the code or by running the command, edit its line, and do step 6.

## Report

- What changed, and why.
- Each command that ran, with its result.
- Commands marked "not run", with the reason.
- Rules that were removed, with the reason.
- The last line of the check, and an explanation for each warning that is left.
