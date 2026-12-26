> Template. Fill the slots and delete lines that do not apply. If the project has no check command, delete the whole section `Check`. Keep it under 60 lines and to about 12 list items. Rules: `format/hosted-light/guide.md`.

# Working notes for small hosted models

The project's facts and limits are in `AGENTS.md`. These notes say how to go through a task.

## Steps

1. Read the request. If it has several parts, list them and finish one before you start the next.
2. Search for the code that the task is about, and for every place that uses it. Read those places before the first edit.
3. Make the smallest change that does the task. Follow the style of the file you edit.

## Check

- After step 3, run `{{narrow check command, such as "npm test -- src/orders"}}`. It passes when {{what the output shows, such as "the last line says 0 failed"}}.
- When all parts are done, run `{{full check command, such as "npm test"}}` once. It passes when {{what the output shows}}.
- If a check fails because of your change, fix the change and run the check again. If it fails for another reason, leave that code alone and report the failure.

## If something goes wrong

- Information is missing: look in `AGENTS.md`, then in the code and docs. If you find one clear answer, use it and name it in the report. If you find none or several, ask the user one question that lists the options.
- The same step fails twice with the same error: stop and report the error.

## Limits

- Ask before a step that is listed under `Ask first` in `AGENTS.md`.
- Leave alone what the task does not need: other code, dependencies, names, formatting. Put ideas in the report.
- A new file follows the pattern of `{{path of a typical file, such as "src/orders/service.ts"}}`.

## Report

When all parts are done, or when you have to stop, write these four lines:

    Result: one sentence on what works now
    Changed: each file and what changed in it
    Checked: each command and its result, or "not checked" with the reason or the error message
    Open: what is left or uncertain, or "nothing"
