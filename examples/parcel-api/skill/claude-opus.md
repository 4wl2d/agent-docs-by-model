---
name: add-carrier-adapter
description: "Add support for a new parcel carrier. Use when the service has to import events from a carrier it does not know yet."
---

# Add a carrier adapter

**Result:** the service imports events from one more carrier, with its status codes mapped and its recorded sample importing cleanly.
**Proof:** `pnpm carrier:verify NAME` ends with `unmapped: 0`, or lists only the codes that you name in the report.

Not for a changed code of an existing carrier; edit its `src/carriers/NAME/codes.ts`.

## Limits

- Create the adapter with `pnpm carrier:new NAME`, with the name in lowercase as in the sample's file name. It also registers it, and a folder made by hand is not imported.
- Send no request to the carrier's live service, because each call is billed. Work from the recorded sample in `fixtures/carriers/`; if there is none, ask for it.
- Map a code only if the carrier's own code list makes its meaning clear. Leave the others unmapped; a wrong status reaches customers by mail.

## What you need to know

- The carrier's code list usually arrives with the request. If it did not, ask for it; the sample alone does not say what a code means.
- An unknown code returns `null`, as `AGENTS.md` requires.
- Where the code list and the sample disagree, follow the list and report the difference.

## Finish

Run the proof once. It is the adapter's test, so no test file is needed; `pnpm check` has to pass as well. Report the codes left unmapped with the reason, and anything in the sample that the list does not explain.
