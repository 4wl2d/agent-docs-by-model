> Template. Fill the slots and delete lines that do not apply. Keep it under 60 lines. Rules: `format/hosted-light/guide.md`.

# Working notes for small hosted models

The project's facts and limits are in `AGENTS.md`. These notes say how to go through a task.

## Steps

1. Read the request. If it has several parts, list them and finish one before you start the next.
2. Search for the code that the task is about, and for every place that uses it. Read those places before the first edit.
3. Make the smallest change that does the task. Follow the style of the file you edit.
4. Run `{{narrow check command, such as "npm test -- src/orders"}}`. It passes when {{what the output shows, such as "the last line says 0 failed"}}.
5. When all parts are done, run `{{full check command, such as "npm test"}}` once.
6. Write the report.

## If something goes wrong

- The check fails because of your change: fix the change and run the check again.
- The check fails for another reason: leave that code alone and report the failure.
- The check cannot run: write "not checked" and the error message in the report.
- Information is missing: look in `AGENTS.md`, then in the code and docs. If you find one clear answer, use it and name it in the report. If you find none or several, ask the user one question that lists the options.
- The same step fails twice with the same error: stop and report the error.

## Limits

- Ask before a step that is listed under `Ask first` in `AGENTS.md`.
- Leave alone what the task does not need: other code, dependencies, names, formatting. Put ideas in the report.
- A new file follows the pattern of `{{path of a typical file, such as "src/orders/service.ts"}}`.

## Report

Use these four lines:

- Result: one sentence on what works now
- Changed: each file and what changed in it
- Checked: each command and its result, or "not checked" and why
- Open: what is left or uncertain, or "nothing"
