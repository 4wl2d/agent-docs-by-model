---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md is missing, has unfilled slots or no longer matches the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Result:** `AGENTS.md` and any nested `AGENTS.md` are true today and follow `.agents/format/docs.md`.

**Proof:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py` ends with `0 error(s)`, and you have fixed or can explain every warning.

Not for README files and other text for people. A repeatable procedure is a skill; use `write-agent-skill`.

`.agents/format/docs.md` holds the sections, the test each line has to pass, and the limits. Read it before you write.

## Limits

- Change agent docs only. If the code or the CI is wrong, or a skill of the project lacks a version, report it.
- Write only what the project shows or the user says. Do not make up a rule. Old docs are claims to check against manifests, CI files, scripts and code.
- Existing rules stay unless they are false, duplicate or enforced by a tool. `.agents/format/docs.md` says under "Updating existing docs" what is no rule, and what stays in `CLAUDE.md`. Each removed line goes into the report with its reason.
- Run each command you list, once. If one is slow, paid or destructive, or cannot run here, write "not run" next to it with the reason.
- The files in `.agents/models/`, the marked blocks and the files under `generated` in `.agents/agent-docs.json` are written by the tools. A correction for one project goes into `AGENTS.md`, also if only one model needs it.
- If git does not hold a doc as it is now, copy it to a new temporary folder before you change it. `install` does this for `AGENTS.md` and `CLAUDE.md` and prints the folder.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files somewhere else.

## What counts

The most useful lines are the `Quick check` and `Full check` with what their output shows when they pass, actions that need the user's approval, and facts that surprise someone who has read the code. A script that deploys, publishes, or migrates or deletes data that a build or a local setup cannot make again belongs under `Ask first`, also if no doc said so; name that in the report. A rule that asks for approval stays, also if the code looks harmless. If a check passes with skipped tests, list the command that runs them. A short file that has these is finished; do not fill sections for the sake of it. If the project has no check, `Commands` says "No check command yet. Add it here with the first test."

What only some tasks need goes into an existing doc, with a line under `Where to look`. During a rollout other docs are not covered; keep the text in `AGENTS.md` and suggest the move in the report.

## If the project has no `.agents/agent-docs.json`

The format is not installed. From a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called `REPO`, run `python3 REPO/tools/agent_docs.py install --project PATH`. If it finds no sessions to choose from, add `--variant HOST=VARIANT` for your model and any others the user names; `python3 REPO/tools/agent_docs.py which --model ID` prints the variant. The same command adds a model later. If the user wants the text without an install, follow `REPO/docs/without-install.md`.

## Report

What changed and why, which commands ran with their result, which are marked "not run", which lines were removed, and the folder of each copy.
