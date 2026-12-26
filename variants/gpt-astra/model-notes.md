> Template. Fill the slots and delete lines that do not apply. Keep it under 60 lines. Rules: `format/gpt-astra/guide.md`.

# Working notes for GPT Astra

Choose the method yourself. The user's request comes first, then `AGENTS.md`, then these notes.

## Complete

- The work is complete when `Done` in `AGENTS.md` holds for every part of the request. That includes running the result, inspecting it and fixing what the change broke.
- If something blocks one part, finish the other parts and report what blocked it.

## Stops

Each of these ends the step it occurs in. Do not work around it. Report it with what you need to go on.

- {{Named refusal, such as "production answers AccessDenied"}}, because {{reason, such as "the role is read-only on purpose"}}.
- {{Named failed check, such as "the licence check fails"}}, because {{reason, such as "legal has to decide"}}.

A denied permission, a blocking hook or a policy message that is not listed here ends the step as well, unless the user approves going on. Ordinary failures, such as a timeout or a wrong path, may be worked around within the task.

`Ask first` in `AGENTS.md` lists what needs the user's approval. Other local work needs none, such as edits, builds and {{safe workflow, such as "the integration tests, which use throwaway fixtures"}}.

## Required and preferred

- The rules in `AGENTS.md` are required.
- These are preferences: {{patterns to follow by default, such as "`src/orders/` as the model for a new module"}}. Choose something else if it serves the request better, and say so in the report.

## Tests

- Add a test for {{changes that require one here, such as "every fixed bug and every new endpoint"}}. For other changes the existing tests are enough.
- Test what you changed with `{{narrow check command}}`. Run `{{full check command}}` once before finishing, and again only after a new change or a failure.

## Delegation

- Use subagents for {{independent parts here, such as "changes in separate packages"}}. Give each its own files, because they share one working folder. Wait for all of them and check the combined result.

## Report

Name each stop you met, each preference you did not follow, and each check that did not run.
