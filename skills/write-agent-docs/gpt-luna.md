---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Input:** a project folder, and what the user wants changed, if they said so.
**Output:** `AGENTS.md`, any nested `AGENTS.md` and the notes in `.agents/models/`, true today and in the format of `.agents/format/docs.md`.
**Check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. It passes when the last line starts with `0 error(s)`.

The check, and running the project's own commands in step 4, are part of this skill. Test commands are included. Run them without a separate request, because the docs may list only commands that were tried or are marked "not run".

Not for README files and other text for people. A procedure with several steps is a skill. For that, use `write-agent-skill`.

## Limits

- Change agent docs only. If the code or the CI is wrong, report it and leave it, because the user asked for docs.
- Write only what you read in a project file or saw in the output of a command. Agents run what these files say, so a made-up command, path or value does damage.
- Keep the existing rules, because their reason may not show in the code. Remove one only if it is false, a duplicate, or enforced by a tool. These are not rules of the project, so delete them: a persona such as "you are a senior engineer", a request for more thinking, general advice such as "write clean code", and a description that repeats the README or the folder names. Report each removed line with the reason.
- When you delete a line, also delete the heading, introduction or reference that has no content without it.
- Do not run a command that is slow (over about five minutes), costs money, or changes or deletes data just to check it. Write "not run" next to it.
- Codex's default sandbox refuses writes to `.agents/`. Ask for approval to run such a step outside the sandbox. If the approval is refused, stop and report it. Do not write the files to another folder, because no host loads them from there.
- Do not edit the text between the `agent-docs:begin` and `agent-docs:end` markers, or the files listed under `generated` in `.agents/agent-docs.json`. `sync.py` overwrites them.

## Steps

Run every command in the root folder of the project. `git rev-parse --show-toplevel` prints it.

1. Look for `.agents/agent-docs.json`. If it is missing, follow "Format not installed" first.
2. Read `.agents/format/docs.md`. Before you change a doc, run `git status --short --ignored FILE` for it. If it prints anything, including an error, copy the doc to a new temporary folder first; `mktemp -d` makes one. If you ran `install` in this session, skip this for every file it wrote: it copied `AGENTS.md` and `CLAUDE.md` if that was needed and printed the folder.
3. Run `python3 .agents/tools/check.py`. Each error is something to fix. Add what the user asked for.
4. Collect the facts from the CI files, then manifests and scripts, then existing docs, then the code. Run each command that you will list:

   | Result | What to write |
   |---|---|
   | It works | The command |
   | It works, but tests fail | The command. The failure goes into the report |
   | It is slow, costs money, changes data, or needs something missing here | The command, with "not run" and the reason next to it |
   | It does not exist | The right one from the CI files. If there is none, nothing, and a line in the report |
   | The project has no check command at all | Under `Commands`: "No check command yet. Add it here with the first test." Under `Done`: nothing about a check, and at least the line "The report says what changed, which commands ran with their result, and what was not checked." |

5. Write each fact in one place:

   | The fact | Where it goes |
   |---|---|
   | True for the whole project | `AGENTS.md`. Move project facts from `CLAUDE.md` there too |
   | True in one folder only | `AGENTS.md` in that folder, and a line under `Where to look` in the root file |
   | Needed for some tasks only | An existing doc, and a line under `Where to look`. If `roll-out-agent-docs` sent you here: `AGENTS.md`, and suggest the move in the report |
   | Plain from the code or README, or enforced by a tool | Nowhere |
   | A script deploys, publishes, migrates or deletes data | Under `Ask first`, with its effect. If no doc asked for that before, say so in the report |

   After the title and one sentence, `AGENTS.md` has these headings, in this order: `Ask first`, `Commands`, `Rules`, `Traps`, `Where to look`, `Done`. Leave out an empty one, except `Commands` and `Done`. The marked block stays at the end, and text between the markers of another tool stays as it is. Each rule is one full sentence in a list, with its exception inside it.
6. Fill the model notes. `.agents/agent-docs.json` lists the variants. For each one whose notes have to change, read `.agents/format/<variant>/guide.md`, then fill the slots in `.agents/models/<variant>.md`. If the file is missing, start from the `model-notes.md` next to the guide. If there is no check command, delete all lines about the check. Keep the other lines and their style, because they were written for that model. Add no project facts except the check commands, written as in `AGENTS.md`.
7. Run the check:

   | What you see | What to do |
   |---|---|
   | `unfilled slot` | Fill every slot in that file, or delete its line. Run the check again |
   | `is empty` | Delete that heading. `Commands` and `Done` have to stay, so fill them as in step 4 |
   | `is out of date` | Run `sync.py` again |
   | Another error | Fix what the line names. After two tries with the same error, stop and report it |
   | A warning | Do what the line says, or explain it in the report |

## Missing data

- A slot has no answer in the project: delete its line. Do not write a likely answer.
- You cannot tell if a rule is still true: keep it and name it in the report.
- Two sources disagree about a command: take the one that works when you run it, and report the other.
- Two sources disagree about a rule or an approval: ask the user.

## Format not installed

Clone `https://github.com/4wl2d/agent-docs-by-model` into a new temporary folder, called `REPO` here, and run `python3 REPO/tools/agent_docs.py install --project PATH`, where `PATH` is the project folder. If the output asks for `--variant HOST=VARIANT`, run the install again with that option for your model, and for each other model the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant. With `--model MODEL` it prints the variant of another model.

If the user wants only the text, do not install. Read `REPO/format/docs.md` and `REPO/variants/<variant>/` in place of `.agents/format/`, and skip steps 3 and 7. `python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants and writes nothing. If it prints `no sessions here`, take your own variant and that of each other model the user names.

## Report

- Changed: each file, what and why, and the folder of its copy if you made one
- Commands that ran: each with its result
- Marked "not run": each with the reason
- Lines removed: each with the reason, or "none"
- Wrong in the code or CI: what you saw, or "nothing"
- Check: the last line of `check.py`

Stop when the check passes and the report is written.
