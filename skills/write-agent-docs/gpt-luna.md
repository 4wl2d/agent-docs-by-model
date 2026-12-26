---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Input:** a project folder, and what the user wants changed, if they said so.
**Output:** `AGENTS.md`, nested `AGENTS.md` files and the notes in `.agents/models/`, true today and in the format of `.agents/format/docs.md`.
**Check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. It passes when the last line starts with `0 error(s)`.

The check and the project's own commands in step 4, tests included, are part of this skill. Run them without a separate request, because the docs list only commands that were tried or are marked "not run".

Not for README files and other text for people. For a procedure with several steps, use `write-agent-skill`.

## Limits

- Change agent docs only. If the code or the CI is wrong, report it and leave it.
- Write only what you read in a project file, saw in the output of a command or were told by the user. Agents follow these files, so a made-up rule, command or path does damage. A slot in the notes that asks for a decision is different, see "Missing data".
- Keep the existing rules. Remove one only if it is false, a duplicate, or enforced by a tool. These are not rules of the project, so delete them: a persona, a request for more thinking, general advice such as "write clean code", and a description that repeats the README or the folder names.
- With a deleted line, delete the heading or sentence that has no content without it.
- Do not run a command that is slow (over about five minutes), costs money, or changes or deletes data just to check it.
- Codex's default sandbox refuses writes to `.agents/`. Ask for approval to run such a step outside the sandbox. If that is refused, stop and report it. Do not write the files elsewhere, because no host loads them there.
- Do not edit the text between the `agent-docs:begin` and `agent-docs:end` markers, or the files listed under `generated` in `.agents/agent-docs.json`. `sync.py` overwrites them.

## Steps

Run every command in the root folder of the project, which `git rev-parse --show-toplevel` prints.

1. Look for `.agents/agent-docs.json`. If it is missing, or the user wants to add a model, follow "Install" first.
2. Read `.agents/format/docs.md`. Before you change a doc, run `git status --short --ignored FILE`. If it prints anything, including an error, copy the doc to a new temporary folder first; `mktemp -d` makes one. Skip this for a file that `install` wrote in this session: it made the needed copies and printed the folder.
3. Run `python3 .agents/tools/check.py`. Each error is something to fix. Add what the user asked for.
4. Collect the facts from the CI files, then manifests and scripts, then existing docs, then the code. Run each command that you will list:

   | Result | What to write |
   |---|---|
   | It runs | The command. If tests fail, put that into the report |
   | It is slow, costs money, changes data, or needs something missing here | The command, with "not run" and the reason next to it |
   | It does not exist | The right one from the CI files. If there is none, only a line in the report |
   | The project has no check command at all | Under `Commands`: "No check command yet. Add it here with the first test." Under `Done`: nothing about a check, and at least the line "The report says what changed, which commands ran with their result, and what was not checked." |

5. Write each fact in one place:

   | The fact | Where it goes |
   |---|---|
   | True for the whole project | `AGENTS.md`. Move project facts from `CLAUDE.md` there too |
   | About a feature of Claude Code, such as plan mode | It stays in `CLAUDE.md`, word for word |
   | True in one folder only | `AGENTS.md` in that folder, and a line under `Where to look` in the root file |
   | Needed for some tasks only | An existing doc, and a line under `Where to look`. If `roll-out-agent-docs` sent you here: `AGENTS.md`, and suggest the move in the report |
   | Plain from the code or README, or enforced by a tool | Nowhere |
   | A script deploys, publishes, migrates or deletes data | Under `Ask first`, with its effect. If no doc asked for that before, say so in the report |

   After its title and one sentence, `AGENTS.md` has these headings in this order: `Ask first`, `Commands`, `Rules`, `Traps`, `Where to look`, `Done`. Leave text between the markers of another tool as it is. Each rule is one full sentence in a list, with its exception inside it.
6. Fill the model notes. `.agents/agent-docs.json` lists the variants. For each one whose notes have to change, read `.agents/format/<variant>/guide.md`, then fill the slots in `.agents/models/<variant>.md` as "Missing data" says. If that file is missing, start from the `model-notes.md` next to the guide. If there is no check command, delete all lines about the check. Keep the other lines and their style, because they were written for that model. Add no project facts except the check commands, written as in `AGENTS.md`.
7. Run the check, and again after each fix:

   | What you see | What to do |
   |---|---|
   | `unfilled slot` | Fill every slot in that file as "Missing data" says |
   | `is empty` | Delete that heading. `Commands` and `Done` have to stay, so fill them as in step 4 |
   | `no version for` | Leave it and report it. It is work for `write-agent-skill` |
   | `problem:` or `error: sync:` with a file or link that exists | Copy what is new in it into `AGENTS.md`, the model notes or `.agents/skill-sources/`. If `git status --short --ignored FILE` prints nothing, delete it; with a link, only the link. Otherwise ask the user first, because nobody could restore it |
   | Another error | Fix what the line names. After two tries with the same error, stop and report it |
   | A warning | Do what the line says, or explain it in the report |

## Missing data

- A slot asks for a fact that the project does not have: delete its line.
- A slot asks for a decision that the project has not made, such as when a new test is needed: write the smallest usual answer, such as "you fix a bug", only in the notes, because `AGENTS.md` binds every model. Report it as your choice, for the user to confirm.
- You cannot tell if a rule is still true: keep it and report it.
- Two sources disagree about a command: take the one that works when you run it, and report the other. About a rule or an approval: ask the user.

## Install

Clone `https://github.com/4wl2d/agent-docs-by-model` into a new temporary folder, called `REPO`. `PATH` is the project folder.

- The format is missing: run `python3 REPO/tools/agent_docs.py install --project PATH`. If the output asks for `--variant HOST=VARIANT`, run it again with that option for your model and the others the user names.
- A model has to be added: run the install with `--variant HOST=VARIANT` for that model. The existing choice stays.

`python3 REPO/tools/agent_docs.py which` prints your host and variant. With `--model MODEL` it prints the variant of another model.

If the user wants only the text, do not install. Read `REPO/format/docs.md` and `REPO/variants/<variant>/` in place of `.agents/format/`, and skip steps 3 and 7. Write notes for your own model and the others the user names. Put them where the host reads them (`REPO/docs/hosts.md`), or into the answer.

## Report

- Changed: each file, what and why, and the folder of its copy if you made one
- Commands: each with its result, or "not run" and the reason
- Lines removed: each with the reason, or "none"
- Your choices: each answer you chose for a slot, or "none"
- Wrong in the code or CI: what you saw, or "nothing"
- Check: the last line of `check.py`

Stop when the report is written and the check passes or shows only errors that step 7 sends to the report.
