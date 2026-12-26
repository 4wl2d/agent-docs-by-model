---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

Result: `AGENTS.md`, nested `AGENTS.md` files and the notes in `.agents/models/` say only what is true today. The check prints `0 error(s)`.

Not for README files or other text for people. Not for a procedure that comes back; use `write-agent-skill`.

## Limits

1. Change only `AGENTS.md` files, `CLAUDE.md`, the notes in `.agents/models/`, and existing docs to which you move text. If the docs show an error in the code or the CI, report it and leave the code alone.
2. Keep every existing rule. Remove one only if it stands there twice, the code proves it false, or a linter or test already enforces it. Report each removed rule with the reason. If you are not sure, keep it and report it as doubtful.
3. Write only what a file, the output of a command or the user says. If you find nothing, leave the line out and report `unknown`.
4. Do not edit the text between the two `agent-docs` markers in `AGENTS.md` and `CLAUDE.md`, or a file listed under `generated` in `.agents/agent-docs.json`.
5. If a write is refused, ask the user to approve that step outside the sandbox. Do not write the files to another folder.

If two limits conflict, follow the one with the lower number.

## Steps

Run the commands in the root folder of the project, which `git rev-parse --show-toplevel` prints. Read files together where you can, such as `cat FILE FILE`, to keep the number of calls low.

1. Look for `.agents/agent-docs.json`. If it is missing, get a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called REPO, and run `python3 REPO/tools/agent_docs.py install --project .`. If it asks for `--variant HOST=VARIANT`, ask the user for the host and the model; `python3 REPO/tools/agent_docs.py which --model MODEL` prints the variant. If the user wants only the text and no install, read `REPO/format/docs.md` and `REPO/variants/` instead of `.agents/format/`, and leave out the last command.

2. Read `.agents/format/docs.md`, which has the headings and their order. Then read `CLAUDE.md` and every file that `find . -name AGENTS.md -not -path "*/node_modules/*"` lists. If the project is not in git, first copy each file that you will change to the same name with `.before-agent-docs` added, unless that copy exists.

If the user asked for one change, do only the step below that covers it, then go to Finish.

3. Fill `AGENTS.md` from these places and move each existing rule under its heading. If a doc and a manifest or CI file disagree, the manifest or CI file is right.

| Section | Take it from | If you find nothing |
|---|---|---|
| Title and one sentence | README, manifest | the folder name alone |
| Ask first | existing docs; scripts that deploy, publish, migrate data or delete | delete the section |
| Commands | manifest scripts such as `package.json` or `Makefile`, CI files | write "No check command is known; ask the user" |
| Rules | existing `AGENTS.md`, `CLAUDE.md`, contributing guide | delete the section |
| Traps | existing docs, surprises from step 4 | delete the section |
| Where to look | files in the docs folder, every nested `AGENTS.md` | delete the section |
| Done | the full check from Commands | keep the line about the report |

Text in `CLAUDE.md` that holds for every model moves to `AGENTS.md`. Lines only for Claude stay there. Text that only some tasks need goes into an existing doc, with a line under `Where to look`. If `roll-out-agent-docs` sent you here, leave it in `AGENTS.md` and suggest the move in the report. Check a nested `AGENTS.md` in the same way. Do not add a new nested file; if a folder needs one, say so in the report.

4. Run each command that you list, except one that deploys, publishes, migrates, deletes, costs money, or needs a password. Do not install packages.

| What happens | What you write |
|---|---|
| it ends without an error | the command |
| it runs, but a test or check fails | the command; the failure goes into the report |
| a tool, package or service is missing | the command and `(not run: needs NAME)` |
| you may not run it, or it takes over five minutes | the command and `(not run: REASON)` |
| the command does not exist | leave it out and report it |

An example of the result, not text to copy:

    ## Commands

    - Test one file: `npm test -- FILE`
    - Full check before finishing: `npm run check` (not run: needs a database)

5. Fill the notes. `.agents/models/` has one file for each variant listed in `.agents/agent-docs.json`. If one is missing, copy `.agents/format/VARIANT/model-notes.md` there without its first line.

For each file with unfilled slots, read `.agents/format/VARIANT/guide.md` and write as it says, because another model may read these notes. Put the commands from step 3 into the command slots. Delete a line whose slot you cannot fill from the project. Notes say how that model works here; facts stay in `AGENTS.md`.

## Finish

Last command: `python3 .agents/tools/sync.py; python3 .agents/tools/check.py`. It is right when it prints `0 error(s)`. Otherwise fix the file that the error names, with all its slots, and run it again, at most five times. Fix each warning too, or explain it in the report.

Report in this form:

    Changed: FILE, what and why
    Commands run: COMMAND, last line of its output
    Not run: COMMAND and reason, or none
    Rules removed: RULE and reason, or none
    Open: doubtful rules, unknown facts, errors in code or CI
