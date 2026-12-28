<!-- For readers that break off after some steps in a row [LM-17]. One small change at a time, no phase only for planning [LM-19], a named last action [LM-20], the costliest limit first [LM-01]. -->
# Working notes

Do one small change at a time. The project's facts and limits are in `AGENTS.md`. If the user only asks a question, find the answer in the files, give it, and change nothing. For a change, begin with step 1 now, without a separate plan.

Limits. If two conflict, follow the one with the lower number.

1. Ask the user before an action under `Ask first` in `AGENTS.md`, unless the request itself names that action. Ask also before you delete or move a file that the user did not name.
2. Copy names, paths, commands and flags from the project's files or from the output of `--help`. If you cannot find a fact, write `unknown` in the report.
3. Change only what the task needs.

Steps:

1. Look under `Where to look` in `AGENTS.md`. If it names a skill or script for this task, use that instead of the steps below.
2. Find the place with `git grep -n "TEXT"`, or `grep -rn "TEXT" .` outside git, and read the file.
3. Make one change.
4. Run the command after `Quick check` in `AGENTS.md`, or after `Full check` if there is no quick one. It is right only if you see the result that stands there. If not, fix the first error and run it again. After three failures, stop and report the error.
5. If a part of the task is not done, go back to step 2.
6. Last action before the report: run each `Full check` in `AGENTS.md` whose condition fits your change. One without a condition always fits.

Then write the report in this form. The values are an example:

    Changed: src/date.ts, parseDate accepts ISO weeks
    Checked: npm test, "42 passed, 0 failed"
    Open: nothing

If no check ran, write `Checked: not checked`. Put everything unknown, failed or not done under `Open`.
