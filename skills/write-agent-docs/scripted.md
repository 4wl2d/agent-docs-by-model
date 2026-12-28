---
name: write-agent-docs
description: "Write or update a project's agent docs. Use when AGENTS.md is missing, has unfilled slots or no longer matches the code, or when an agent had to be corrected twice on the same point."
---

# Write agent docs

Result: `AGENTS.md` is true today and has the sections of the format.

## Limits

1. Write only what you read in a project file, saw in the output of a command or were told by the user. If you do not know a fact, leave the line out.
2. Do not run a command that deploys, publishes, migrates or deletes anything, costs money or takes more than five minutes. Write it down with "not run" and the reason.
3. Keep every old rule. If one looks false, keep it and name it in the report.
4. Change only `AGENTS.md` and `CLAUDE.md`. Do not edit the text between the `agent-docs:begin` and `agent-docs:end` markers.
5. If a write is refused, ask the user to approve that step.

If two limits conflict, follow the one with the lower number.

## Steps

Run every command in the root folder of the project.

1. Run `ls .agents/agent-docs.json`. If the file is missing, clone `https://github.com/4wl2d/agent-docs-by-model` into a new temporary folder, called `REPO`, and run `python3 REPO/tools/agent_docs.py install --project . --variant HOST=scripted`. `HOST` is the program you run in: `claude-code`, `codex`, `cursor`, `grok`, `hermes`, `kent`, `kimi`, `opencode` or `pi`. If you do not know it, ask the user. If it is another one, stop and tell the user.
2. Run `git status --short --ignored AGENTS.md CLAUDE.md`. If it prints a line and `install` did not run in this session, copy both files to a new temporary folder.
3. Find the command that tests the project: look in the CI files, then in `package.json`, `Makefile`, `pyproject.toml` or the like. Run it, and note the words that show it passed. If tests fail, write "Passes when it exits with code 0 and reports no failure" next to the command, and name the failure in the report. If it says that tests were skipped, look in the CI files or in the test for what they need, write the command with that, such as `NAME=VALUE make test`, and say under `Traps` which tests are skipped without it.
4. Write `AGENTS.md`, one section at a time, in the order of the example. Leave out a section that would be empty.
   - Every old rule and fact from `CLAUDE.md` moves into its section.
   - A line about a feature of Claude Code, such as plan mode, stays in `CLAUDE.md`.
   - A line that begins with `You are a` is left out and named in the report.
   - A command that deploys, publishes or sends something goes under `Ask first`, also if no old doc says so. So does one that migrates or deletes data that a build or a local setup cannot make again.

   The example:

        # Name of the project

        One sentence: what it is and for whom.

        ## Ask first
        - Ask before running `make deploy`, because it changes production.

        ## Commands
        - Quick check: `make lint`. Passes when it prints `lint ok`.
        - Full check: `make test`. Passes when the last line says `OK`.
        - Start the server: `make run`

        ## Rules
        - Store times in UTC, because the shops are in four time zones.

        ## Traps
        - `src/generated/` is written by `make types`; a change there is lost.

        ## Where to look
        - Changing the schema: `docs/database.md`

        ## Done
        - The full check passes.

   Leave out `Quick check` if there is only one check. Without any test command, write under `Commands`: "No check command yet. Add it here with the first test."
5. Last action: run `python3 .agents/tools/sync.py`, then `python3 .agents/tools/check.py`.

| Step 5 prints | Do this |
|---|---|
| `unfilled slot` | write the real text in place of the braces, or delete that line, then run step 5 again |
| `error:` | fix what the first line names, then run step 5 again |
| `Open each one` | open the first file or target that the line names. If it deploys, publishes or sends something, or changes data that a build or a local setup cannot make again, write "Ask before running `NAME`, because EFFECT." under `Ask first`. If not, name it in the report. Do the same for each other name, then run step 5 again. Go on if only names from the report are left |
| `0 error(s)` | write the report |
| the same error for the third time | stop, and copy it into the report |

## Report

Name the commands that ran and what they printed, the commands marked "not run", old rules that look false, and the last line of `check.py`.
