---
name: add-carrier-adapter
description: "Add support for a new parcel carrier. Use when the service has to import events from a carrier it does not know yet."
---

# Add a carrier adapter

**Outcome:** the service imports events from one more carrier. Its adapter is registered, its status codes are mapped, and its recorded sample imports cleanly.
**Complete when:** `pnpm carrier:verify NAME` ends with `unmapped: 0`, or lists only codes that you name in the report, and `pnpm check` passes. The first command is the adapter's test, so no test file is needed.

The user's request wins over this file. A changed code of an existing carrier is a different job; edit its `src/carriers/NAME/codes.ts`.

## Required

- Create the adapter with `pnpm carrier:new NAME`, because it also registers it. `NAME` is in lowercase, as in the sample's file name. A folder made by hand is not imported.
- Map a code in `src/carriers/NAME/codes.ts` only if the carrier's own code list makes its meaning clear, because a wrong status reaches customers by mail. Leave the others unmapped.
- Where the code list and the sample disagree, follow the list and report the difference.
- An unknown code returns `null`, as `AGENTS.md` requires. The created adapter already does this.

## Stops

- Send no request to the carrier's live service, because each call is billed. The recorded sample `fixtures/carriers/NAME.json` is the only source of events. If it is missing, ask the user for it. Do not record or invent one.
- If the code list did not come with the request, ask for it, because the sample does not say what a code means. Create the adapter in the meantime. Do not fill the mapping from another carrier or from memory.

A denied permission, a blocking hook or a policy message ends the step as well, unless the user approves going on. Ordinary failures, such as a wrong path, may be worked around within the task.

## Report

The codes left unmapped with the reason, anything in the sample that the list does not explain, and what was not checked.
