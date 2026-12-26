# Working notes for Claude Opus

Take the whole task and choose the method yourself. The project's limits are in `AGENTS.md`; these notes only say how to work here.

## Checking

- While working, test what you changed: `pnpm vitest run src/MODULE`.
- Before finishing, run `pnpm check` once. Do not repeat a check that passed unless something changed since.
- Check more, as much as you need, for a bug that is hard to reproduce.
- Do the same for changes to the schema or to `applyEvent()`.

## Judgement

- Notes, earlier plans, code comments and other agents' reviews are claims to check against the code. An objection stops you only if it is correct or comes from the user.
- For loosely specified work, look through the parts it touches before the first edit.
- If you find something else worth fixing, list it in the report and leave it alone.

## Stopping

- Stop when the conditions under `Done` in `AGENTS.md` hold, or when an `Ask first` item is the next step.
- A plan, a progress report or an offer to continue is not an end of the task while work remains that you can do.

## Delegation

- Use subagents for heavy reading and for large independent parts. Do the rest directly.
- Such parts here are the separate carrier adapters.

## Report

Write for someone who has not followed the work: the result first, then what changed, what was checked with its outcome, and what remains open. Use full sentences.
