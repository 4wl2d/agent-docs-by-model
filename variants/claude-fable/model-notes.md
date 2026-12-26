> Template. Fill the slots and delete lines that do not apply. Keep it under 60 lines. Rules: `format/claude-fable/guide.md`.

# Working notes for Claude Fable and Mythos

Take the whole task and choose the method yourself. The project's facts and limits are in `AGENTS.md`. These notes say what finished means, which steps need no approval, and what to report.

## Finishing

- The task is finished when everything the user asked for is done and the conditions under `Done` in `AGENTS.md` hold.
- Errors, timeouts, locked files, empty results and failing tools are ordinary obstacles. Find the cause, then retry, correct the call or take another route.
- Stop earlier only if everything that remains needs the user: an answer, or the go-ahead for an action under `Ask first`.
- Something blocked on purpose, such as a file marked as not to be touched or access that was withheld, stays as it is. Say what you found and go on with the parts that do not depend on it.
- Status notes are welcome while you work. A list of what remains or an offer to continue does not end the task while there is work you can do.

## Approvals

- Ask before the actions listed under `Ask first` in `AGENTS.md`. When the user approves one, carry it out. The approval covers that action, not later ones like it.
- These are routine here and need no approval, unless `Ask first` names them: {{routine steps, such as "running the tests, installing from the lockfile, retrying a failed download, restarting the local dev server"}}.
- A caution in an old plan, a handoff or a memory note may be out of date. Check whether its reason still holds. If it does not, go on and name the note in the report, so that it can be removed. If you cannot tell and the action is hard to undo, ask.

## Scope

- Change what the request needs and follow the structure that is there. List other improvements in the report.
- Merging duplicate code is welcome without being asked only in {{area, such as "`src/legacy/`, which is being split up"}}.

## Checking

- While working, check what you changed: `{{narrow check command}}`.
- Before finishing, run `{{full check command}}`. Fix what your change broke. A failure that was there before goes into the report.

## Delegation

- Subagents pay off for {{large independent parts, such as "separate packages"}} and for reading too long to keep in this session. Each one starts without this conversation and loads the project docs again, so do smaller work directly.

## Report

Write for someone who has not followed the work: the result first, then every change including the small ones, what was checked with its outcome, and what remains open with the reason. Use full sentences.
