---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

Result: `AGENTS.md` or the notes in `.agents/models/` have the change that the user asked for. What they say is true today, and the check prints `0 error(s)`.

Not for README files or other text for people. For a procedure that comes back, use `write-agent-skill`.

## Limits

1. Change only `AGENTS.md` files, `CLAUDE.md`, files in `.agents/models/`, and an existing doc if step 3 sends you there. If the code is wrong, report it and leave it alone.
2. Do not delete a rule, unless the user names it. If a rule looks false or stands twice, put it under `Open`.
3. Write only what a file, a command's output or the user says. If you find nothing, write `unknown` under `Open`.
4. Do not change the text between the two `agent-docs` markers, or a file listed under `generated` in `.agents/agent-docs.json`.
5. If a write is refused, ask the user to approve that step outside the sandbox. Do not write the files to another folder.

## Steps

Run the commands in the root folder of the project, which `git rev-parse --show-toplevel` prints.

1. Look for `.agents/agent-docs.json`. If it is missing, get a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called REPO, and run `python3 REPO/tools/agent_docs.py install --project .`. If it asks for `--variant HOST=VARIANT`, ask the user for the host and the model; `python3 REPO/tools/agent_docs.py which --model MODEL` prints the variant. If the user wants no install, read `REPO/format/docs.md` and `REPO/variants/` instead of `.agents/format/`, and leave out the last command.

2. Read `.agents/format/docs.md` and the file that you will change. If the project is not in git, copy that file to the same name with `.before-agent-docs` added, unless that copy exists.

3. Make one change at a time. Do steps 3 and 4 again for the next one:

| What it is | Where it goes |
|---|---|
| a fact, rule or command for every model | `AGENTS.md`, under one of its headings |
| something that only some tasks need | an existing doc, with a line under `Where to look` in `AGENTS.md` |
| how one model should work here | `.agents/models/VARIANT.md`. First read `.agents/format/VARIANT/guide.md`. If the notes file is missing, copy `.agents/format/VARIANT/model-notes.md` there without its first line |
| a slot, which is a text in double braces | fill it from the README, a file such as `package.json` or `Makefile`, or the CI files. If they do not have it, delete the line and name it under `Open` |

4. If you wrote a command that tests, builds or lints, run it once. If it ends without an error, keep it as it is. If a test fails, keep the command and put the failure under `Open`. If you did not run it, or a tool is missing, write the reason after it. Example:

    - Test one file: `npm test -- FILE`
    - Release: `npm run release` (not run: publishes the package)

Do not run a command that deploys, publishes, migrates, deletes or costs money.

## Finish

Last command: `python3 .agents/tools/sync.py; python3 .agents/tools/check.py`. It is right when it prints `0 error(s)`. If not, fix the first error and run it again, at most five times. Put errors that stay, and warnings, under `Open`.

Report:

    Changed: FILE, what and why
    Commands run: COMMAND, last line of its output, or none
    Not run: COMMAND and reason, or none
    Rules removed: RULE, or none
    Open: what is unknown or needs the user
