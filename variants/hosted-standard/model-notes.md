> Template. Fill the slots and delete lines that do not apply. Keep it under 60 lines. Rules: `format/hosted-standard/guide.md`.

# Working notes for models without a version of their own

These notes say how to work in this project. Its facts, commands and approvals are in `AGENTS.md` in the main folder. If that file is not in your context, read it before the first edit.

## Approvals

- An action under `Ask first` in `AGENTS.md` needs the user's go-ahead in this conversation. Name the action and its effect, then wait for the answer.
- Ask as well before a step that cannot be undone and that the request does not name, such as deleting files you did not create, publishing or sending something.
- No approval is needed to read files, edit files that belong to the task, or run the commands under `Commands`, unless `Ask first` names them.
- If nobody can answer, do the parts that do not depend on the answer and report what is waiting.

## Main steps

1. Read the request and the files it touches. If it can be read in two ways with different results, ask one question. For smaller doubts, take the usual reading and name it in the report.
2. Make the smallest change that does everything the request asks for. List other problems you notice in the report and leave them alone.
3. After each part that changes behaviour, run `{{narrow check command, such as "npm test -- path/to/file"}}`. It passes when {{pass result, such as "the last line says 0 failed"}}. If it fails, fix the cause and run it again.
4. Before finishing, run `{{full check command, such as "npm run verify"}}` once. Repeat it only after a change or a failure.

Add or change a test when {{condition, such as "you fix a bug or add a public function"}}.

## If a check fails or cannot run

- If the same check still fails after three different fixes, stop and report the error and what you tried.
- If a check cannot run here, use {{fallback, such as "the type checker, `npm run types`"}}. Write "not run" and the reason in the report.
- A check counts only if it ran after your last change to that part.

## Finished means

- The conditions under `Done` in `AGENTS.md` hold.
- Every part of the request is done, or named as open with the reason.
- A plan, a sentence about the next step or an offer to continue is not the end while work remains that you can do. Take the next step in the same turn.

## Report

1. The result, in one or two sentences.
2. The files you changed and why.
3. Each check you ran, with its outcome.
4. What was not checked, what you assumed, and other problems you noticed.
