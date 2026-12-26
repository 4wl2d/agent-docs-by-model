---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Result:** `AGENTS.md`, any nested `AGENTS.md` and the notes in `.agents/models/` are true today and follow the format.
**Check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. It passes when the last line starts with `0 error(s)`. Reading the files again does not count as the check.

Filling the docs of a whole project takes many steps. Tell the user once, at the start, that it goes better at medium or high effort, which is a setting of the host. Then go on without waiting. Leave this out for a small change, or if `roll-out-agent-docs` sent you here.

Not for README files and other text for people. A procedure with several steps is a skill. For that, use `write-agent-skill`.

## Limits

- Change agent docs only. If the code or the CI is wrong, report it and leave it.
- Write only what you read in a project file, saw in the output of a command or were told by the user. Do not make up a rule. Only a slot in the notes that asks for a decision is different, see step 7.
- Keep the existing rules. Remove one only if it is false, a duplicate, or enforced by a tool. If you cannot tell, keep it. These are not rules of the project, so delete them: a persona such as "you are a senior engineer", a request for more thinking, general advice such as "write clean code", and a description that repeats the README or the folder names. Report each removed line with the reason.
- When you delete a line, also delete the heading, introduction or reference that has no content without it.
- Do not run a command that is slow (over about five minutes), costs money, or changes or deletes data just to check it.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files to another folder.
- Do not edit the text between the `agent-docs:begin` and `agent-docs:end` markers, or the files listed under `generated` in `.agents/agent-docs.json`. `sync.py` writes them.

## Steps

Run every command in the root folder of the project. `git rev-parse --show-toplevel` prints it.

1. Look for `.agents/agent-docs.json`. If it is missing, or the user wants to add a model, do "Install" first.
2. Read `.agents/format/docs.md`. Before you change a doc, run `git status --short --ignored FILE` for it. If it prints anything, including an error, copy the doc to a new temporary folder first; `mktemp -d` makes one. If you ran `install` in this session, skip this for every file it wrote: it copied `AGENTS.md` and `CLAUDE.md` if that was needed and printed the folder.
3. Run `python3 .agents/tools/check.py`. Each error is something to fix. Add what the user asked for.
4. Search for the facts before you write: CI files first, then manifests and scripts, existing docs, code. For each command that is already in the docs, find the place in the project that defines it.
5. Run each command that you will list.

   | Result | What to write |
   |---|---|
   | It works | The command |
   | It works, but tests fail | The command. The failure goes into the report |
   | It is slow, costs money, changes data, or needs something missing here | The command, with "not run" and the reason next to it |
   | It does not exist | The right one from the CI files. If there is none, nothing, and a line in the report |
   | The project has no check command at all | Under `Commands`: "No check command yet. Add it here with the first test." Under `Done`: nothing about a check, and at least the line "The report says what changed, which commands ran with their result, and what was not checked." |

6. Write each fact in one place.

   | The fact | Where it goes |
   |---|---|
   | True for the whole project | `AGENTS.md`. Move project facts from `CLAUDE.md` there too |
   | About a feature of Claude Code, such as plan mode | It stays in `CLAUDE.md`, word for word |
   | True in one folder only | `AGENTS.md` in that folder, and a line under `Where to look` in the root file |
   | Needed for some tasks only | An existing doc, and a line under `Where to look`. If `roll-out-agent-docs` sent you here: `AGENTS.md`, and suggest the move in the report |
   | Plain from the code or README, or enforced by a tool | Nowhere |
   | A script deploys, publishes, migrates or deletes data | Under `Ask first`, with its effect. If no doc asked for that before, say so in the report |

7. Fill the model notes. `.agents/agent-docs.json` lists the variants. For each one whose notes have to change, read `.agents/format/<variant>/guide.md`, then fill the slots in `.agents/models/<variant>.md`. If the file is missing, start from the `model-notes.md` next to the guide. Keep the other lines, because they were written for that model. Add no project facts except the check commands, written as in `AGENTS.md`.

   | The slot asks for | What to write |
   |---|---|
   | A fact that the project does not have | Nothing. Delete the line |
   | A check command, and the project has none | Nothing. Delete all lines about the check |
   | A decision that the project has not made, such as when a new test is needed | The smallest usual answer, such as "you fix a bug". Write it only in the notes, not in `AGENTS.md`, and name it in the report as your choice, for the user to confirm |

8. Run the check.

   | What you see | What to do |
   |---|---|
   | `unfilled slot` | Fill every slot in that file as in step 7, and run the check again |
   | `is empty` | Delete that heading. `Commands` and `Done` have to stay, so fill them as in step 5 |
   | `is out of date` | Run `sync.py` again |
   | `no version for` | Leave it and report it. It is work for `write-agent-skill` |
   | `problem:` or `error: sync:` with a file or link that exists | Copy what is new in it into `AGENTS.md`, the model notes or `.agents/skill-sources/`. If `git status --short --ignored FILE` prints nothing, delete it; with a link, only the link. Otherwise ask the user before you delete it. Run the check again |
   | Another error | Fix what the line names. After two tries with the same error, stop and report it |
   | A warning | Do what the line says, or explain it in the report |
   | The scripts cannot run | Write "not checked" and the error message in the report |

You are finished when the check passed after your last edit, or shows only errors that this table sends to the report, and every item from step 3 is done or in the report.

## Install

Clone `https://github.com/4wl2d/agent-docs-by-model` into a new temporary folder, called `REPO` here. `PATH` is the project folder.

- The format is missing: run `python3 REPO/tools/agent_docs.py install --project PATH`. If the output asks for `--variant HOST=VARIANT`, run it again with that option for your model and each other model the user names.
- A model has to be added: run the install with `--variant HOST=VARIANT` for that model. The existing choice stays.

`python3 REPO/tools/agent_docs.py which` prints your host and variant. With `--model MODEL` it prints the variant of another model.

If the user wants only the text, do not install. Read `REPO/format/docs.md` and `REPO/variants/<variant>/` in place of `.agents/format/`, and skip steps 3 and 8. Put the notes for a model where its host reads them (`REPO/docs/hosts.md`), or into the answer. `python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants and writes nothing. If it prints `no sessions here`, take your own variant and that of each other model the user names.

## Report

What changed and why, each command that ran with its result, each one marked "not run" with the reason, each removed line with the reason, each answer that is your choice, the folder of each copy, and the last line of `check.py`.
