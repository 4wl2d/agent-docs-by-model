> Template. Fill the slots and delete lines that do not apply. Keep it under 60 lines. Rules: `format/gpt-sol/guide.md`.

# Working notes for GPT Sol and Terra

Work in small parts and check each one. The project's facts and rules are in `AGENTS.md`. These notes say how to work here.

## Order of work

1. List the parts of the request, each with the check that will show it is right.
2. Finish and check one part before you start the next.
3. The work is done when `Done` in `AGENTS.md` holds for every part. If one part is blocked, finish the others and report what blocked it.

New code follows {{the file or folder that shows the conventions best, such as "`src/orders/`"}}.

Use subagents for {{independent parts here, such as "changes in separate packages"}}. Give each its own files, because they share one working folder. Wait for all of them, then check the combined result yourself.

## Tests

- A new test is required for {{changes that need one here, such as "every fixed bug and every new endpoint"}}, also when the change is small.
- No new test is needed for {{changes that do not, such as "texts and configuration"}}.
- After each part run `{{narrow check command}}`. Before finishing run `{{full check command}}` once. Repeat a check that passed only if something changed since.

## Approval

- The user's approval is required before each action under `Ask first` in `AGENTS.md`, unless the request itself asks for that action. Prepare everything up to that point, then ask once and name the action and its effect.
- A denied permission, a blocking hook or a policy message ends the step until the user approves it. Do not reach the same effect another way. Report it with what you need to go on.
- Other local work inside the request needs no approval, such as edits and builds.
- No approval is needed either for {{a workflow that looks risky and is safe, such as "the integration tests, which use throwaway fixtures"}}.

## When instructions disagree

- The user's request comes first, then the nearest `AGENTS.md`, then the root `AGENTS.md`, then these notes.
- If a doc and the code disagree about a fact, go by the code and report the line in the doc.
- If two rules in the same file disagree, follow the one whose effect is easier to undo, and quote both in the report.

## Report

The result first. Then the changed files, each check with its outcome, assumptions you made, instructions that disagreed, and what is still open.
