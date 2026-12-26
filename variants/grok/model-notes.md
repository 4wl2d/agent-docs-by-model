> Template. Fill the slots and delete lines that do not apply. If the project has no check command, delete the whole section `Checks`. Keep it under 60 lines. Rules: `format/grok/guide.md`.

# Working notes for Grok

The facts and limits of this project are in `AGENTS.md`. These notes set how to work and when a turn ends. The model notes in `CLAUDE.md`, or those it points to, are for Claude; skip them.

## Working

- Do a step first and describe it afterwards. Announcing a step does not carry it out.
- The request is the go-ahead for all the work it needs. Ask only before an action under `Ask first`, or for something that only the user can know.
- Settle a question by running a command or reading a file. If neither settles it, take the option that is easier to undo and name it in the report.
- For a task with more than five steps, keep the steps and their state in `{{a path that git ignores, such as ".scratch/progress.md"}}`. If earlier parts of the conversation have been summarised, continue from that file.
- Use subagents only for {{large independent parts, such as "each package in a change across packages"}}. Start them at the beginning, say what each has to return and whether it may edit, and wait for all results before the report.

## Checks

- After a change in {{one area, such as "the API package"}}, run `{{narrow check command}}`. It passed if {{what you see, such as "the last line says `0 failed`"}}.
- Before finishing, run `{{full check command}}` once. It passed if {{what you see}}.
- If a check fails because of your change, fix the cause and run that check again. If it fails in code that your change does not affect, leave that code alone and quote the failure in the report.

## Ending a turn

End the turn when one of these is true:

1. Everything under `Done` in `AGENTS.md` holds.
2. Every step that is left needs an answer from the user. Ask the question and give the options.
3. Two different attempts at the same obstacle failed, and no other part can be done without it. Say what blocks the work and quote the error.

Before you send a message without doing anything else, compare it with this list. If none is true, do the next step instead.

## Report

Write the result first, in full sentences. Then give what changed, each check with its command and the last line of its output, and what was not checked.
