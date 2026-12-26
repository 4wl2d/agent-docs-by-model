> Template. Fill the slots and delete lines that do not apply. If the project has no check command, delete the whole section `Check`. Keep it under 60 lines. Rules: `format/kimi/guide.md`.

# Working notes for Kimi

The facts and limits of this project are in `AGENTS.md`. These notes set what belongs to a task, which steps are required, and what the report contains.

## What belongs to a task

- Change what the request names and what that change needs to work.
- One task here usually touches only {{the folders of one task, such as "one package under `packages/` and its tests"}}.
- Do not add what nobody asked for, such as new dependencies, config files or refactoring of neighbouring code. List such ideas in the report.
- If a request can be read in two ways, look for the answer in the code, its tests and the docs. If it is not there, ask when the readings lead to different results that are hard to undo, such as stored data or public functions. In other cases take the reading that changes least and name it in the report.
- A new file follows the pattern of `{{path of a typical file, such as "src/orders/service.ts"}}`.

## Required steps

Do these for every change, in this order. A step is done when you have seen its result.

1. Read the code or text to change. Result: you know which files will change.
2. Make the change. Result: `git status --short` shows only files that belong to the request or were changed before you started.
3. Compare the diff with the request, part by part. Result: every part is done, or is named as open in the report.

Launch one subagent for each {{large independent part, such as "package in a change across packages"}}. Put the paths, the limits and the form of the answer into its task, because it does not see this conversation. Do everything else directly.

## Check

For a change to code, do this between steps 2 and 3. A change to docs alone does not need it.

- Run `{{narrow check command}}`. Result: {{what you see, such as "the last line says `0 failed`"}}.
- When all changes are made, run `{{full check command}}` once. Result: {{what you see}}.

A failure that `AGENTS.md` names as known is not part of your task.

## When a step fails

- Read the first error in the output and change something before you run the same command again.
- If the error is in code that your change does not affect, leave that code alone and quote the error in the report.
- After three runs with the same error, stop. Report the command, the error and what you tried.

## Report

Use at most four parts: the result, the changed files, each check with its command and the last line of its output, and what is left (open parts, readings you chose, ideas you did not carry out).
