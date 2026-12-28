---
name: write-agent-skill
description: "Write or convert a skill with a version per grade of model. Use when a repeated procedure should become a skill, or an existing skill has to change or work for more models."
---

# Write agent skill

Result: a script does the repeated commands, and `AGENTS.md` names it.

A skill with a version for every grade needs a stronger model. This version turns a fixed series of commands into a script, which is often enough. If the user wants a full skill, or an old skill converted, do nothing. Tell the user which stronger model could do it, and stop.

## Limits

1. Do not run a command that deploys, publishes, deletes data or costs money. Ask the user first.
2. Use only commands that you found in a project file, or that the user gave you.
3. Write only one new script and one line in `AGENTS.md`.
4. If a write is refused, ask the user to approve that step.

If two limits conflict, follow the one with the lower number.

## Steps

1. Write the commands into one script in the folder `scripts/`, in their order. `NAME` in the next steps is its name: a verb and an object, such as `build-notes`. The second line is `set -euo pipefail`. If the script needs a value, take it from the first argument, and print one line that says what is missing if it is not there.
2. Run `bash scripts/NAME.sh` with a real value. If it fails, fix the first error and run it again. After three failures, stop and report the error.
3. Add one line to `AGENTS.md` under `Commands`: what the script does, then the exact command.
4. Last action: run `python3 .agents/tools/check.py`, if that file exists.

| Step 4 prints | Do this |
|---|---|
| `0 error(s)` | write the report |
| an error about your line | fix the line, then run step 4 again |
| any other error, or the third failure | copy it into the report |

## Report

Name the script, the command that ran and what it printed, the line in `AGENTS.md`, and the last line of the check.
