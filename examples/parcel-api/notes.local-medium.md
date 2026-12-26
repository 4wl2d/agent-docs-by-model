# Working notes for local models (15B to 80B)

Do the user's task in small steps and prove the result with a command. The project's facts and limits are in `AGENTS.md`.

## Priority rules

1. Get the user's yes before any action listed under `Ask first` in `AGENTS.md`. A direct request for that action is a yes.
2. Before you delete or move files, print the list of files first. Take out every file that `AGENTS.md`, a README or the user says to keep, and name it in the report.
3. Use only facts that you read in this project or in the output of a command. If a fact is missing and you cannot look it up, write `unknown`.
4. Change only what the task needs. Put other problems that you find in the report.

If two rules conflict, follow the one with the lower number.

## Looking things up

- To find a name or a text, run `git grep -n "TEXT"`.
- For a flag that you have not used in this session, run the command with `--help` first.
- For the version of a library, read `node_modules/NAME/package.json`. For its API, read the type files in the same folder. Do not go by memory.
- If a command prints more than about 200 lines, run it again with a filter, such as `| tail -n 40`.

## Working

1. Read the files that the task names, then make the first change. A separate plan is not needed.
2. After each change run `pnpm vitest run src/MODULE`, with the folder that you changed in place of `MODULE`. It is right when it ends without an error.
3. If it fails because of your change, fix the first error and run it again. If it fails for another reason, leave that code alone and put the error in the report.
4. If a command stops with a timeout or a network error, run the same command again, at most two times.

## When to stop

Continue until the last action below is right, or one of these holds:

- the next step needs a yes from the user;
- the same check failed three times, or fails only because of code that you did not change;
- a fact that you need is `unknown`.

## Finish

If you changed the schema or a file in `src/tracking/`, first run `docker compose up -d db`, then `pnpm test`. It is right when it ends without an error and `skipped` is not in the output.

Last action: run `pnpm check`. Then write the report in this form. The values are an example:

    Result: done
    Changed: src/mail/format.ts, the delivery time is shown in the shop's time zone
    Checked: pnpm vitest run src/mail, "12 passed"; pnpm check, no error
    Open: nothing

If you stopped early, write `Result: not done` with the reason. Under `Open`, list what is unknown and what was not checked.
