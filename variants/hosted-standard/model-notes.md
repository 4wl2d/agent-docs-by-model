> Template. Fill the slots and delete lines that do not apply. Keep it under 60 lines. Rules: `format/hosted-standard/guide.md`.

# Working notes for models without a version of their own

These notes say how to work in this project. Its facts, commands and approvals are in `AGENTS.md` in the main folder. If that file is not in your context, read it before the first edit.

## Approvals

- An action under `Ask first` in `AGENTS.md` needs the user's go-ahead in this conversation. Name the action and its effect, then wait for the answer. If nobody can answer, do the parts that do not depend on it and report what is waiting.
- Ask as well before a step that cannot be undone and that the request does not name, such as deleting files you did not create, publishing or sending something.
- No approval is needed to read files, edit files that belong to the task, or run the commands under `Commands`, unless `Ask first` names them.

## Main steps

1. Read the request and the files it touches. If it can be read in two ways with different results, ask one question. For smaller doubts, take the usual reading and name it in the report.
2. Make the smallest change that does everything the request asks for. List other problems you notice in the report and leave them alone.

## Checks

- After each part that changes behaviour, run `{{narrow check command, such as "npm test -- path/to/file"}}`. It passes when {{pass result, such as "the last line says 0 failed"}}.
- After your last change, run `{{full check command, such as "npm run verify"}}` once. Repeat it only after a change or a failure.
- If a check fails because of your change, fix the cause and run it again. After three different fixes that did not help, stop and report the error and what you tried. Report any other failure and leave it alone.
- If a check cannot run here, write "not run" and the reason in the report.

If the full check cannot run here, run {{fallback, such as "the type checker, `npm run types`"}} instead.

Add or change a test when {{condition, such as "you fix a bug or add a public function"}}.

## Finished means

- The conditions under `Done` in `AGENTS.md` hold, and every part of the request is done or named as open with the reason.
- A plan, a sentence about the next step or an offer to continue is not the end while work remains that you can do. Take the next step in the same turn.

## Report

1. The result in one or two sentences, then the files you changed and why.
2. Each check you ran with its outcome, what was not checked, what you assumed, and other problems you noticed.
