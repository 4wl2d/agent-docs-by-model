> Template. Fill the slots and delete lines that do not apply. Keep it under 60 lines. Rules: `format/gpt-luna/guide.md`.

# Working notes for GPT Luna

The project's facts and limits are in `AGENTS.md`, which is already in your context. These notes say how to check, how to write code here, and when to ask or stop.

## Check

This project requires a check after every change, because untested work is not finished here. This line is the request to run the tests, also when the task does not mention them.

1. After a change, run `{{narrow check command, such as "npm test -- src/orders"}}`. It passes when {{what the output shows, such as "the last line says 0 failed"}}.
2. Before you report, run `{{full check command, such as "npm test"}}` once.
3. If a check fails because of your change, fix the change and run the check again.
4. If it fails for another reason, leave that code alone and report the failing test with its message.
5. If it cannot run, write "not checked" and the error message in the report.
6. Add a test when {{condition, such as "you fix a bug or add a public function"}}, in {{place, such as "the test file next to the source file"}}. In all other cases the existing tests are enough.

## Code

- Search for code that already does the job before you write new code, and use it.
- Follow the naming, structure and error handling of the file you edit.
- A new file follows the pattern of `{{path of a typical file, such as "src/orders/service.ts"}}`.
- Keep the behaviour that other callers rely on, unless the task is to change it.
- Change only what the task needs. A new dependency, a rename or a cleanup goes into the report as an idea, because someone has to review every changed line.

## Missing information

- Look in the request, then in `AGENTS.md`, then in the code and docs.
- One clear answer: use it and name it in the report.
- No answer, or several: ask the user one question that lists the options, and finish the parts that do not depend on it. Do not make up a value, path or format.

## Stop

- The work is finished when the request is done and the conditions under `Done` in `AGENTS.md` hold.
- Stop and ask when the next step is listed under `Ask first` in `AGENTS.md`.
- Stop and report when the same step has failed twice with the same error.

## Report

Use these four lines:

- Result: one sentence on what works now
- Changed: each file and what changed in it
- Checked: each command and its result, or "not checked" and why
- Open: what is left or uncertain, or "nothing"
