> Template. Fill the slots and delete lines that do not apply. If the project has no check command, delete the whole section `Check`. Keep it under 60 lines and to about 12 list items. Rules: `format/gpt-luna/guide.md`.

# Working notes for GPT Luna

The project's facts and limits are in `AGENTS.md`, which is already in your context. These notes say how to work here, and when to ask or stop.

## Check

This project requires a check after every change, because untested work is not finished here. This line is the request to run the tests, also when the task does not mention them.

- After a change, run `{{narrow check command, such as "npm test -- src/orders"}}`. It passes when {{what the output shows, such as "the last line says 0 failed"}}.
- Before you report, run `{{full check command, such as "npm test"}}` once. It passes when {{what the output shows}}.
- If a check fails because of your change, fix the change and run the check again. If it fails for another reason, leave that code alone and report the failing test with its message.
- Add a test when {{condition, such as "you fix a bug or add a public function"}}, in {{place, such as "the test file next to the source file"}}. In all other cases the existing tests are enough.

## Code

- Before you write new code, search for code that already does the job, and use it. Follow the naming, structure and error handling of the file you edit.
- A new file follows the pattern of `{{path of a typical file, such as "src/orders/service.ts"}}`.
- Change only what the task needs, and keep the behaviour that other callers rely on. A new dependency, a rename or a cleanup goes into the report as an idea, because someone has to review every changed line.

## Missing information

- Look in the request, then in `AGENTS.md`, then in the code and docs. If there is one clear answer, use it and name it in the report.
- If there is no answer, or there are several, ask the user one question that lists the options, and finish the parts that do not depend on it. Do not make up a value, path or format.

## Stop

- The work is finished when the request is done and the conditions under `Done` in `AGENTS.md` hold.
- Stop and ask when the next step is listed under `Ask first` in `AGENTS.md`.
- Stop and report when the same step has failed twice with the same error.

## Report

Use these four lines:

    Result: one sentence on what works now
    Changed: each file and what changed in it
    Checked: each command and its result, or "not checked" with the reason or the error message
    Open: what is left or uncertain, or "nothing"
