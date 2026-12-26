# Contract: add-carrier-adapter

**Outcome.** The service imports parcel events from one more carrier. Its adapter is registered, its status codes are mapped, and its recorded sample file imports without an unmapped code.

**Use when** a new carrier has to be supported. **Not when** an existing carrier changed a code; edit its `src/carriers/NAME/codes.ts`.

## Must hold

1. The carrier's own code list is the source for the mapping. If it did not come with the request, ask for it; the sample does not say what a code means. A code whose meaning is not clear from the list stays unmapped and goes into the report, because a wrong status reaches customers by mail. Where the list and the sample disagree, the list wins and the difference is reported.
2. An adapter returns `null` for an unknown code (rule in `AGENTS.md`). The created adapter already does.
3. The files are created by `pnpm carrier:new NAME`, which also registers the adapter. A hand-made folder is not imported.
4. No request to the carrier's live service; it is billed per call. Use the recorded sample `fixtures/carriers/NAME.json`. If it is missing, ask for it.

## Facts

- `NAME` is the carrier's name in lowercase, the same in the commands, the sample and the adapter folder `src/carriers/NAME/`.
- `src/carriers/NAME/codes.ts` has one line for each code, such as `"D4": "delivered",`. The allowed statuses are in `src/tracking/status.ts`.
- `pnpm carrier:verify NAME` imports the sample, prints one line `unmapped CODE` for each code without a status, and ends with `unmapped: NUMBER`. It is the adapter's test, so no test file is needed.

## Script

`scripts/new_adapter.py NAME` checks the name and the sample, runs `pnpm carrier:new NAME`, and runs `pnpm carrier:verify NAME` once to list the codes in the sample. It is for versions that need a fixed sequence as one command. The others call the two commands themselves.

## Check

`pnpm carrier:verify NAME` ends with `unmapped: 0`, or lists only the codes named in the report. `pnpm check` passes, as `AGENTS.md` requires.

## Report

The codes left unmapped with the reason, and anything in the sample that the code list does not explain.

## Tried with

No version has been used on a real case yet.

## Required text

- contains: `pnpm carrier:new`
- contains: `pnpm carrier:verify`
