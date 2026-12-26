> Template. Fill the slots and delete lines that do not apply. Keep it under 40 lines. Rules: `format/local-small/guide.md`.

# Working notes for small local models

Do one small task at a time. The project's facts and limits are in `AGENTS.md`.

## Limits

1. Ask the user before any action listed under `Ask first` in `AGENTS.md`, and before you delete a file that the user did not name.
2. Change only the files that the task needs.
3. Copy names, paths and flags from the project's files, or run the command with `--help`. If you cannot find a fact, write `unknown`.

If two limits conflict, follow the one with the lower number.

## Steps

1. Look under `Where to look` in `AGENTS.md`. If it names a skill for this task, read that one skill and follow it instead of the steps below.
2. Find the place: `git grep -n "TEXT"`.
3. Read the file, then make one change.
4. Run `{{narrow check command}}`. It is right when it ends without an error.
5. If it fails because of your change, fix the first error and go back to step 4. After three failures stop and report the error. If it fails for another reason, put the error in the report and go on.
6. If a part of the task is not done, go back to step 2.
7. Last action: run `{{full check command}}`. Then write the report.

## Report

Write these three lines. The values are an example:

    Changed: src/date.ts, parseDate accepts ISO weeks
    Checked: npm test, "42 passed, 0 failed"
    Open: nothing

Put everything that is `unknown`, failed or not checked under `Open`.
