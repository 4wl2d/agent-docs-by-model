---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md or the model notes are missing, have unfilled slots, or no longer match the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

Result: `AGENTS.md` or the notes in `.agents/models/` have the change that the user asked for. What they say is true today, and the check prints `0 error(s)`.

Not for README files or other text for people. For a procedure that comes back, use `write-agent-skill`.

## Limits

1. Change only `AGENTS.md` files, `CLAUDE.md`, files in `.agents/models/`, and files that the table in step 3 or under Finish names. If the code or the CI is wrong, report it and leave it alone.
2. Do not delete a rule, unless the user names it. If a rule looks false or stands twice, put it under `Open`. With each line that you delete, delete the heading or sentence that has no content without it.
3. Write only what a file, a command's output or the user says. Do not make up a rule. Only a slot in the notes that asks for a decision is different, see step 3. If you find nothing, write `unknown` under `Open`.
4. Do not change the text between the two `agent-docs` markers, or a file listed under `generated` in `.agents/agent-docs.json`.
5. If a write is refused, ask the user to approve that step outside the sandbox. Do not write the files to another folder.

## Steps

Run the commands in the root folder of the project, which `git rev-parse --show-toplevel` prints.

1. Look for `.agents/agent-docs.json`, which lists the variants in use. If it is there and no model has to be added, go to step 2. Otherwise get a checkout of `https://github.com/4wl2d/agent-docs-by-model`, called REPO, and do the first row that fits:

| Case | What to do |
|---|---|
| the user wants only the text and no install | read `REPO/format/docs.md` and `REPO/variants/` instead of `.agents/format/`, and leave out the last command. Put notes where `REPO/docs/hosts.md` says that the host reads them, or into the answer |
| the file is missing | run `python3 REPO/tools/agent_docs.py install --project .` |
| the user wants to add a model | run `python3 REPO/tools/agent_docs.py install --project . --variant HOST=VARIANT` for that model. The existing choice stays |

If the install asks for `--variant HOST=VARIANT`, run it again with that option. If the user did not name the host and the model, ask for them. `python3 REPO/tools/agent_docs.py which --model MODEL` prints the variant.

2. Read `.agents/format/docs.md` and the file that you will change. For a file in `.agents/models/`, also read `.agents/format/VARIANT/guide.md`. Before you change a file, run `git status --short --ignored FILE`. If it prints anything, including an error, run `D=$(mktemp -d) && cp FILE "$D" && echo "$D"` first and put the printed folder into the report. If you ran the install in this session, skip this for every file it wrote. It copied `AGENTS.md` and `CLAUDE.md` if that was needed and printed the folder.

3. Make one change at a time. Do steps 3 and 4 again for the next one:

| What it is | Where it goes |
|---|---|
| a fact, rule or command for every model | `AGENTS.md`, under one of its headings |
| something that only some tasks need | an existing doc, with a line under `Where to look` in `AGENTS.md`. During a rollout: `AGENTS.md`, and suggest the move under `Open` |
| a line about a feature of Claude Code, such as plan mode | it stays in `CLAUDE.md`, unchanged |
| a persona such as "you are a senior engineer", a request for more thinking, advice such as "write clean code", or text that repeats the README or the folder names | nowhere, because it is not a rule. If the file has it, delete it and report it |
| how one model should work here | `.agents/models/VARIANT.md`. If the notes file is missing, copy `.agents/format/VARIANT/model-notes.md` there without its first line |
| a slot, which is a text in double braces, that asks for a fact | fill it from the README, a file such as `package.json` or `Makefile`, or the CI files. If they do not have it, delete the line and name it under `Open` |
| a slot that asks for a decision which nobody has made, such as when a new test is needed | write the smallest usual answer, such as "you fix a bug", only in the notes and not in `AGENTS.md`. Name it under `Open` as your choice, for the user to confirm |

4. If you wrote a command that tests, builds or lints, run it once. If it ends without an error, keep it as it is. If a test fails, keep the command and put the failure under `Open`. If the command does not exist, leave it out and put that under `Open`. If you did not run it, or a tool is missing, write the reason after it. Example:

    - Test one file: `npm test -- FILE`
    - Release: `npm run release` (not run: publishes the package)

Do not run a command that is slow, deploys, publishes, migrates, deletes or costs money.

If the project has no check command, write under `Commands` "No check command yet. Add it here with the first test." Under `Done`, write at least "The report says what changed, which commands ran with their result, and what was not checked." Then delete the lines about the check in the notes.

## Finish

Last command: `python3 .agents/tools/sync.py; python3 .agents/tools/check.py`. It is right when it prints `0 error(s)`, or only errors that the table puts under `Open`. If not, fix the first other error as the table says and run it again, at most five times. Do what a warning says, if the limits allow it. Put errors and warnings that stay under `Open`, with the reason.

| What it prints | What to do |
|---|---|
| `no version for` | leave it and put it under `Open`; it is work for `write-agent-skill` |
| `problem:` or `error: sync:` with a file or link that exists | copy what is new in it into `AGENTS.md`, the notes or `.agents/skill-sources/`. If `git status --short --ignored FILE` prints nothing, delete FILE; with a link, only the link. Otherwise ask the user before you delete it |
| another error | fix the file that it names |

Report:

    Changed: FILE, what and why, folder of its copy
    Commands run: COMMAND, last line of its output, or none
    Not run: COMMAND and reason, or none
    Lines removed: LINE and reason, or none
    Open: your choices to confirm, what is unknown or needs the user
