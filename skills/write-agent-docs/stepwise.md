---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md is missing, has unfilled slots or no longer matches the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Result:** `AGENTS.md` and any nested `AGENTS.md` are true today and follow `.agents/format/docs.md`.
**Check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. It passes when the last line starts with `0 error(s)`. Reading the files again does not count as the check. The request for this job is also the user's request to run this check and the commands that you list in the docs.

Not for README files and other text for people. A procedure with several steps is a skill. For that, use `write-agent-skill`.

## Limits

- Change agent docs only. If the code or the CI is wrong, report it and leave it.
- Write only what you read in a project file, saw in the output of a command or were told by the user. Do not make up a rule.
- Do not run a command that is slow (over about five minutes), costs money, or changes or deletes data just to check it.
- Do not edit `.agents/models/`, the text between the `agent-docs:begin` and `agent-docs:end` markers, or the files under `generated` in `.agents/agent-docs.json`. The tools write them.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files to another folder.

## Steps

Run every command in the root folder of the project. `git rev-parse --show-toplevel` prints it.

1. Look for `.agents/agent-docs.json`. If it is missing, or the user wants to add a model, do "Install" first.
2. Read `.agents/format/docs.md`. Before you change a doc, run `git status --short --ignored FILE` for it. If it prints anything, including an error, copy the doc to a new temporary folder first; `mktemp -d` makes one. Skip this for the files that `install` wrote in this session: it made the copies itself.
3. Run `python3 .agents/tools/check.py`. Each error is something to fix. Add what the user asked for.
4. Search for the facts before you write: CI files first, then manifests and scripts, existing docs, code. For each command that is already in the docs, find the place in the project that defines it. Open every script and every target of a Makefile or manifest, and list those that deploy, publish or send something, or that migrate or delete data that a build or a local setup cannot make again.
5. Run each command that you will list.

   | Result | What to write |
   |---|---|
   | It works | The command. For `Quick check` and `Full check` also "Passes when" and the words that its output showed |
   | It works, but tests fail | The command, and "Passes when it exits with code 0 and reports no failure", because you have not seen a run that passes. The failure goes into the report |
   | It works, but tests are skipped | Find in the CI files or in the test what they need. List the command with that, such as `NAME=VALUE make test`, and run it. Under `Traps`: which tests are skipped without it |
   | It is slow, costs money, changes data, or needs something missing here | The command, with "not run" and the reason next to it |
   | It does not exist | The right one from the CI files. If there is none, nothing, and a line in the report |
   | The project has no check command at all | Under `Commands`: "No check command yet. Add it here with the first test." |

6. Write each fact in one place, as a full sentence.

   | The fact | Where it goes |
   |---|---|
   | True for the whole project | `AGENTS.md`. Move project facts from `CLAUDE.md` there too |
   | About a feature of Claude Code, such as plan mode | It stays in `CLAUDE.md`, word for word |
   | True in one folder only | `AGENTS.md` in that folder, and a line under `Where to look` in the root file |
   | Needed for some tasks only | An existing doc, and a line under `Where to look`. If `roll-out-agent-docs` sent you here: `AGENTS.md`, and suggest the move in the report |
   | Plain from the code or README, or enforced by a tool | Nowhere |
   | A command or script from the list in step 4 | Under `Ask first`, with its effect. If no doc asked for that before, say so in the report |

7. Go through the old text line by line.

   | The old line | What to do |
   |---|---|
   | A rule or fact that is true, or you cannot tell | It has to be in the new text. If it is missing, add it |
   | A rule that asks for approval | It stays, also if the command looks harmless in the code. Report the difference |
   | False, a duplicate, or enforced by a tool | Leave it out, and report it with the reason |
   | A persona such as "you are a senior engineer", a request for more thinking, general advice such as "write clean code", or a description that repeats the README or the folder names | Leave it out, and report it |

   Delete a heading, introduction or reference that has no content left.
8. Run the check.

   | What you see | What to do |
   |---|---|
   | `unfilled slot` | Fill it as in steps 5 and 6, or delete the line |
   | `is empty` | Delete that heading. `Commands` and `Done` have to stay, so fill them |
   | `is out of date` | Run `sync.py` again |
   | `no outcome.md` or the same for another grade | Leave it and report it. It is work for `write-agent-skill` |
   | `problem:` or `error: sync:` with a file or link that exists | Copy what is new in it into `AGENTS.md` or `.agents/skill-sources/`. If `git status --short --ignored FILE` prints nothing, delete it. Otherwise ask the user first. Of a link, delete only the link, and only if the line says `delete the link` |
   | Another error | Fix what the line names. After two tries with the same error, stop and report it |
   | A warning | Do what the line says, or explain it in the report |
   | The scripts cannot run | Write "not checked" and the error message in the report |

You are finished when the check passed after your last edit, or shows only errors that this table sends to the report, and every item from step 3 is done or in the report.

## Install

Clone `https://github.com/4wl2d/agent-docs-by-model` into a new temporary folder, called `REPO` here. `PATH` is the project folder. Run `python3 REPO/tools/agent_docs.py install --project PATH`. If the output asks for `--variant HOST=VARIANT`, or a model has to be added, run it with that option for your model and each other model the user names. `python3 REPO/tools/agent_docs.py which --model ID` prints the variant.

If the user wants only the text, do not install. Do what `REPO/docs/without-install.md` says.

## Report

What changed and why, each command that ran with its result, each one marked "not run" with the reason, each removed line with the reason, the folder of each copy, and the last line of `check.py`.
