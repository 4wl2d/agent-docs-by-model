---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

Result: `AGENTS.md`, nested `AGENTS.md` files and the notes in `.agents/models/` say only what is true today. The check prints `0 error(s)`.

Not for README files or other text for people. Not for a procedure that comes back; use `write-agent-skill`.

## Limits

1. Change only `AGENTS.md` files, `CLAUDE.md`, the notes in `.agents/models/`, existing docs to which you move text, and files that the table under Finish names. If the docs show an error in the code or the CI, report it and leave the code alone.
2. Keep every existing rule. Remove one only if it stands there twice, the code proves it false, or a linter or test already enforces it. If you are not sure, keep it and report it as doubtful. A persona such as "you are a senior engineer", a request for more thinking, general advice such as "write clean code" and text that repeats the README or the folder names are not rules. Delete them. With a deleted line, delete the heading or sentence that has no content without it. Report each removed line with the reason.
3. Write only what a file, the output of a command or the user says. Do not make up a rule. Only a slot in the notes that asks for a decision is different, see step 5. If you find nothing, leave the line out and report `unknown`.
4. Do not edit the text between the two `agent-docs` markers in `AGENTS.md` and `CLAUDE.md`, or a file listed under `generated` in `.agents/agent-docs.json`.
5. If a write is refused, ask the user to approve that step outside the sandbox. Do not write the files to another folder.

If two limits conflict, follow the one with the lower number.

## Steps

Run the commands in the root folder of the project, which `git rev-parse --show-toplevel` prints. Read files together where you can, such as `cat FILE FILE`, to keep the number of calls low.

1. Look for `.agents/agent-docs.json`. If it is there and no model has to be added, go to step 2. Otherwise get a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called REPO, and do the first row that fits:

| Case | What you do |
|---|---|
| the user wants only the text and no install | read `REPO/format/docs.md` and `REPO/variants/` instead of `.agents/format/`, write notes only for the models that the user names, and leave out the last command. Put the notes where `REPO/docs/hosts.md` says that the host reads them, or into the answer |
| the file is missing | run `python3 REPO/tools/agent_docs.py install --project .` |
| the user wants to add a model | run `python3 REPO/tools/agent_docs.py install --project . --variant HOST=VARIANT` for that model. The existing choice stays |

If the install asks for `--variant HOST=VARIANT`, run it again with that option. If the user did not name the host and the model, ask for them. `python3 REPO/tools/agent_docs.py which --model MODEL` prints the variant.

2. Read `.agents/format/docs.md`, which has the headings and their order. Then read `CLAUDE.md` and every file that `find . -name AGENTS.md -not -path "*/node_modules/*"` lists. Before you change a file, run `git status --short --ignored FILE`. If it prints anything, including an error, run `D=$(mktemp -d) && cp FILE "$D" && echo "$D"` first and put the printed folder into the report. If you ran the install in this session, skip this for every file it wrote. It copied `AGENTS.md` and `CLAUDE.md` if that was needed and printed the folder.

If the user asked for one change, use steps 3 to 5 only for that change, then go to Finish.

3. Fill `AGENTS.md` from these places and move each existing rule under its heading. If a doc and a manifest or CI file disagree, the manifest or CI file is right.

| Section | Take it from | If you find nothing |
|---|---|---|
| Title and one sentence | README, manifest | the folder name alone |
| Ask first | existing docs; scripts that deploy, publish, migrate data or delete | delete the section |
| Commands | manifest scripts such as `package.json` or `Makefile`, CI files | write "No check command yet. Add it here with the first test." Do the same if there are commands, but no check |
| Rules | existing `AGENTS.md`, `CLAUDE.md`, contributing guide | delete the section |
| Traps | existing docs, surprises from step 4 | delete the section |
| Where to look | files in the docs folder, every nested `AGENTS.md`, the project's own skills | delete the section |
| Done | the full check from Commands | at least the line "The report says what changed, which commands ran with their result, and what was not checked." |

Text in `CLAUDE.md` that holds for every model moves to `AGENTS.md`. A line about a feature of Claude Code, such as plan mode, stays there unchanged. Text that only some tasks need goes into an existing doc, with a line under `Where to look`. If `roll-out-agent-docs` sent you here, leave it in `AGENTS.md` and suggest the move in the report. Check a nested `AGENTS.md` in the same way. Do not add a new nested file; if a folder needs one, say so in the report.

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

For each file that has unfilled slots or has to change, read `.agents/format/VARIANT/guide.md` and write as it says, because another model may read these notes. Put the commands from step 3 into the command slots. If the project has no check command, delete all lines about the check. Notes say how that model works here; facts stay in `AGENTS.md`.

| The slot asks for | What you write |
|---|---|
| a fact that the project does not have | nothing; delete the line |
| a decision that the project has not made, such as when a new test is needed | the smallest usual answer, such as "you fix a bug", only in the notes and not in `AGENTS.md`. Name it under `Open` as your choice, for the user to confirm |

## Finish

Last command: `python3 .agents/tools/sync.py; python3 .agents/tools/check.py`. It is right when it prints `0 error(s)`, or only errors that the table puts under `Open`. Otherwise do what the table says and run it again, at most five times.

| What it prints | What you do |
|---|---|
| `no version for` | leave it and put it under `Open`; it is work for `write-agent-skill` |
| `problem:` or `error: sync:` with a file or link that exists | copy what is new in it into `AGENTS.md`, the notes or `.agents/skill-sources/`. If `git status --short --ignored FILE` prints nothing, delete FILE; with a link, only the link. Otherwise ask the user before you delete it |
| another error | fix the file that it names, with all its slots |
| a warning | fix it, or explain it in the report |

Report in this form:

    Changed: FILE, what and why, folder of its copy
    Commands run: COMMAND, last line of its output
    Not run: COMMAND and reason, or none
    Lines removed: LINE and reason, or none
    Open: your choices to confirm, doubtful rules, unknown facts, errors in code or CI
