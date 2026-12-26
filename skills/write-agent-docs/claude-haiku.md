---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

**Result:** `AGENTS.md`, any nested `AGENTS.md` and the notes in `.agents/models/` are true today and follow the format.
**Check:** `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`. It passes when the last line starts with `0 error(s)`. Reading the files again does not count as the check.

Not for README files and other text for people. A procedure with several steps is a skill. For that, use `write-agent-skill`.

## Limits

- Change agent docs only. If the code or the CI is wrong, report it and leave it.
- Write only what you read in a project file or saw in the output of a command.
- Keep the existing rules. Remove one only if it is false, a duplicate, or enforced by a tool, and report it with the reason. If you cannot tell, keep it.
- Do not run a command that is slow (over about five minutes), costs money, or changes or deletes data just to check it.
- If a write is refused, ask for approval to run that step outside the sandbox. Do not write the files to another folder.
- Do not edit the text between the `agent-docs:begin` and `agent-docs:end` markers, or the files listed under `generated` in `.agents/agent-docs.json`. `sync.py` writes them.

## Steps

Run every command in the root folder of the project. `git rev-parse --show-toplevel` prints it.

1. Look for `.agents/agent-docs.json`. If it is missing, install the format as described under "Not installed".
2. Read `.agents/format/docs.md`. If the project is not in git, first copy each doc you will change to `<name>.before-agent-docs`, unless that copy exists.
3. Run `python3 .agents/tools/check.py`. Each error is something to fix. Add what the user asked for.
4. Search for the facts before you write: CI files first, then manifests and scripts, existing docs, code. For each command that is already in the docs, find the place in the project that defines it.
5. Run each command that you will list.

   | Result | What to write |
   |---|---|
   | It works | The command |
   | It works, but tests fail | The command. The failure goes into the report |
   | It is slow, costs money, changes data, or needs something missing here | The command, with "not run" and the reason next to it |
   | It does not exist | The right one from the CI files. If there is none, nothing, and a line in the report |

6. Write each fact in one place.

   | The fact | Where it goes |
   |---|---|
   | True for the whole project | `AGENTS.md`. Move project facts from `CLAUDE.md` there too |
   | True in one folder only | `AGENTS.md` in that folder, and a line under `Where to look` in the root file |
   | Needed for some tasks only | An existing doc, and a line under `Where to look`. If `roll-out-agent-docs` sent you here: `AGENTS.md`, and suggest the move in the report |
   | Plain from the code or README, or enforced by a tool | Nowhere |
   | A script deploys, publishes, migrates or deletes data | Under `Ask first`, with its effect. If no doc asked for that before, say so in the report |

7. Fill the model notes. `.agents/agent-docs.json` lists the variants. For each one whose notes have to change, read `.agents/format/<variant>/guide.md`, then fill the slots in `.agents/models/<variant>.md`. If the file is missing, start from the `model-notes.md` next to the guide. Delete a line if nothing in the project answers its slot. Keep the other lines, because they were written for that model.
8. Run the check.

   | What you see | What to do |
   |---|---|
   | `unfilled slot` | Fill every slot in that file. If the project has no answer, delete the line. Run the check again |
   | `is out of date` | Run `sync.py` again |
   | Another error | Fix what the line names. After two tries with the same error, stop and report it |
   | A warning | Fix it, or explain it in the report |
   | The scripts cannot run | Write "not checked" and the error message in the report |

You are finished when the check passed after your last edit and every item from step 3 is done or in the report.

## Not installed

Clone `https://github.com/4wl2d/agent-docs-by-model` into a new temporary folder, called `REPO` here, and run `python3 REPO/tools/agent_docs.py install --project PATH`, where `PATH` is the project folder. If the output asks for `--variant HOST=VARIANT`, run the install again with that option for your model, and for each other model the user names. `python3 REPO/tools/agent_docs.py which` prints your host and variant. With `--model MODEL` it prints the variant of another model.

If the user wants only the text, do not install. Read `REPO/format/docs.md` and `REPO/variants/<variant>/` in place of `.agents/format/`, and skip steps 3 and 8. `python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants and writes nothing. If it finds no sessions, take the variant that `agent_docs.py which` prints.

## Report

What changed and why, each command that ran with its result, each one marked "not run" with the reason, each removed rule with the reason, and the last line of `check.py`.
