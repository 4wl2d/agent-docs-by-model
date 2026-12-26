> Template. Fill the slots and delete lines that do not apply. If the project has no check command, delete the whole section `Check`. Keep it under 60 lines and to about 10 list items. Rules: `format/local-medium/guide.md`.

# Working notes for local models (15B to 80B)

Do the user's task in small steps. The project's facts and limits are in `AGENTS.md`.

## Priority rules

1. Get the user's yes before any action listed under `Ask first` in `AGENTS.md`. A direct request for that action is a yes.
2. Before you delete or move files, print the list of files first. Take out every file that `AGENTS.md`, a README or the user says to keep, and name it in the report.
3. Use only facts that you read in this project or in the output of a command. For a flag, that is the output of `--help`. If a fact is missing and you cannot look it up, write `unknown`.
4. Change only what the task needs. Put other problems that you find in the report.

If two rules conflict, follow the one with the lower number.

## Working

- Read the files that the task names, then make the first change. A separate plan is not needed. To find a name or a text, run `git grep -n "TEXT"`.
- For the version or API of a library, read `{{lock file or folder with the installed source, such as "node_modules/NAME/package.json"}}`. Do not go by memory.
- If a command stops with a timeout or a network error, run the same command again, at most two times. If a command prints more than about 200 lines, use a filter, such as `| tail -n 40`.

For {{a routine of several commands, such as "a test build"}}, run `{{script that does all of it}}` instead of the single commands.

## Check

- After each change run `{{narrow check command}}`. It is right when it ends without an error.
- If a check fails because of your change, fix the first error and run it again. After three failures stop and report the error. If it fails for another reason, leave that code alone and put the error in the report.
- Last action before the report: run `{{full check command}}`. It is right when it ends without an error.

## Finish

Go on until every part of the task is done. Stop earlier only if a line above tells you to, if the next step needs a yes from the user, or if a fact that you need is `unknown`. Then write the report in this form. The values are an example:

    Result: done
    Changed: src/date.ts, parseDate accepts ISO weeks
    Checked: npm test, "42 passed, 0 failed"
    Open: nothing

If you stopped early, write `Result: not done` with the reason. If no check ran, write `Checked: not checked`. Under `Open`, list what is unknown and what was not checked.
