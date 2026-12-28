---
name: add-carrier-adapter
description: "Add support for a new parcel carrier. Use when the service has to import events from a carrier it does not know yet."
---

# Add a carrier adapter

**Result:** the service imports events from one more carrier, with its status codes mapped and its recorded sample importing cleanly.

**Proof:** `pnpm carrier:verify NAME` ends with `unmapped: 0`, or lists only the codes that you name in the report. It is the adapter's test, so no test file is needed. `pnpm check` passes too.

`NAME` is the carrier's name in lowercase, as in `fixtures/carriers/NAME.json`. For a changed code of an existing carrier, edit its `src/carriers/NAME/codes.ts` instead.

## Limits

- Create the adapter with `pnpm carrier:new NAME`. It also registers it, and a folder made by hand is not imported.
- Send no request to the carrier's live service, because each call is billed. Work from the recorded sample; if there is none, ask for it.
- Map a code in `src/carriers/NAME/codes.ts` only if the carrier's own code list makes its meaning clear, because a wrong status reaches customers by mail. The list usually comes with the request. If it did not, ask for it; the sample does not say what a code means.
- An unknown code returns `null`. The created adapter already does that.
- Where the code list and the sample disagree, follow the list and report the difference.

## Report

The codes left unmapped with the reason, and anything in the sample that the list does not explain.
