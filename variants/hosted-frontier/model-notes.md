> Template. Fill the slots and delete lines that do not apply. If the project has no check command, delete the whole section `Checking`. Keep it under 60 lines. Rules: `format/hosted-frontier/guide.md`.

# Working notes for a frontier model

Take the whole task and choose the method yourself. The project's facts, commands and approvals are in `AGENTS.md`; if it is not in your context, read it first. These notes say how to work here.

## Checking

- Test what you changed: `{{narrow check command, such as "npm test -- path/to/file"}}`.
- Before finishing, run `{{full check command, such as "npm run verify"}}` once. Repeat a check only after a change or a failure.
- Check more for {{the risky areas here, such as "schema migrations and payment code"}}.

## Scope and approval

- An action under `Ask first` in `AGENTS.md` needs the user's go-ahead. Name the action and its effect, then wait. Other steps that the request covers need no approval.
- Make the change that was asked for. If you find something else worth fixing, list it in the report and leave it alone.

## Stopping

- Stop when the conditions under `Done` in `AGENTS.md` hold. A plan, a first version or an offer to continue is not the end while work remains that you can do.
- If one part is blocked, finish the parts that do not depend on it. Then report what blocks the rest and what you tried.

## Delegation

- If this host has subagents, use them for large independent parts, such as separate packages, and for heavy reading. Do the rest directly.

## Report

Write for someone who has not followed the work: the result first, then what changed, which checks ran with their outcome, what was not checked, and what remains open.
