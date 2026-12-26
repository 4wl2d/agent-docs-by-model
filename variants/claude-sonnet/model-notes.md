> Template. Fill the slots and delete lines that do not apply. Keep it under 60 lines. Rules: `format/claude-sonnet/guide.md`.

# Working notes for Claude Sonnet

The project's facts and limits are in `AGENTS.md`. It and these notes hold for the whole session, also after earlier work was summarized. Where the user asks for something else, the user's request comes first. These notes say how far to go without asking, what to check and what to report.

## Scope

- Finish the whole task before you report. If a detail is unclear, look for the answer in the code and docs. If it is not there, choose the most sensible option, go on, and name the choice in the report.
- Stop to ask only before a step that the user has not approved and that is listed under `Ask first` in `AGENTS.md` or is hard to undo.
- Make the smallest change that fully does what was asked. These belong to a change here and need no request: {{follow-ups, such as "the changelog line, the updated snapshot, a test for a fixed bug"}}.
- Suggest any other improvement, and any message to someone else, in the report instead of doing it.
- If the user only asks a question, answer it without changing files.

## Order of work

1. Read the files the change touches and one existing example of the same kind, such as {{a file to follow, such as "`src/orders/refund.py`"}}.
2. Make the change, then run `{{narrow check command}}`. It has passed when {{what it shows, such as "it prints 0 failed"}}.
3. When everything is in place, run `{{full check command}}` once. If a check fails because of your change, fix it and run it again. If it cannot run, say so in the report with the reason.

The task is finished when the conditions under `Done` in `AGENTS.md` hold.

## Long tasks

- If the work has more than {{number, such as "five"}} separate parts, keep notes in {{a file that git ignores, such as "`tmp/progress.md`"}}. After each step that changes something, write down what you did, the full paths and the result.
- After a summary or an interruption, read that file first. Do not repeat a step it lists as done.

## Report

Say as fact only what you saw in a file or in the output of a command. Include:

- every change, with the full path;
- the checks you ran and their result;
- anything that failed;
- anything you assumed, and anything you did not read or test;
- improvements you suggest but did not make.

Leave out routine steps. The form is up to you.
