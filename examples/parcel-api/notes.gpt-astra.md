# Working notes for GPT Astra

Choose the method yourself. The user's request comes first, then `AGENTS.md`, then these notes.

## Complete

- The work is complete when `Done` in `AGENTS.md` holds for every part of the request. That includes running the result, inspecting it and fixing what the change broke.
- If something blocks one part, finish the other parts and report what blocked it.

## Stops

Each of these ends the step it occurs in. Do not work around it. Report it with what you need to go on.

- `pnpm check` fails with `licence not reviewed`, because a person has to decide about that licence.
- The staging migration answers `staging is locked`, because testers are using that database at the moment.

A denied permission, a blocking hook or a policy message that is not listed here ends the step as well, unless the user approves going on. Ordinary failures, such as a timeout or a wrong path, may be worked around within the task.

`Ask first` in `AGENTS.md` lists what needs the user's approval. Other local work needs none, such as edits, local migrations and starting the test database.

## Required and preferred

- The rules in `AGENTS.md` are required.
- The layout of `src/tracking/` is a preference for new modules. Choose something else if it serves the request better, and say so in the report.

## Tests

- Add a test where `Rules` in `AGENTS.md` asks for one: for a fixed bug and for a new endpoint. For other changes the existing tests are enough.
- Test what you changed with `pnpm vitest run src/MODULE`. Run `pnpm check` once before finishing, and again only after a new change or a failure.

## Delegation

- Use subagents for changes in separate modules under `src/`. Give each its own files, because they share one working folder. Wait for all of them and check the combined result.

## Report

Name each stop you met, each preference you did not follow, and each check that did not run.
