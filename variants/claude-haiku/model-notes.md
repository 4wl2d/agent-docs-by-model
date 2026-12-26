> Template. Fill the slots and delete lines that do not apply. Keep it under 60 lines. Rules: `format/claude-haiku/guide.md`.

# Working notes for Claude Haiku

The project's facts and limits are in `AGENTS.md`. These notes say how to work here.

## Start

- Before the first edit, search the project for each name you are going to change, and open the places that use it.
- Open only the files the task needs.
- Skip {{large or generated folders, such as "`gen/` and `fixtures/`"}}, unless the task is about them.

## Check

The task is not finished until the check has passed after your last edit, or until a line below tells you to report it instead. A syntax check or reading the code again does not count as the check.

- After your last edit to a file, run `{{narrow check command, such as "npm test -- src/orders"}}`. It passes when {{what the output shows, such as "the last line says 0 failed"}}.
- Before you finish, run `{{full check command, such as "npm test"}}` once.
- If the check fails because of your change, fix it and run the check again. If it fails for another reason, leave that code alone and report the failure.
- If the check cannot run, run `{{fallback command, such as "npm run typecheck"}}` instead, and report that only this ran.
- If nothing can run, write "not checked" and the error message in the report.

## Finish

Keep working until every part of the request is done and the conditions under `Done` in `AGENTS.md` hold.

A plan or a list of remaining work is not the end. Stop earlier only in these cases, and say which one it is:

- the next step is listed under `Ask first` in `AGENTS.md`;
- you need a fact that is not in the project and only the user has;
- the same step failed twice with the same error.

Change only what the task needs. Put other ideas in the report.

## Report

Say what works now, which files changed, each check with its result or "not checked", and what is still open.
