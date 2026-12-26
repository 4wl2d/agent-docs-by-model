---
name: add-carrier-adapter
description: "Add support for a new parcel carrier. Use when the service has to import events from a carrier it does not know yet."
---

# Add a carrier adapter

Result: the service imports events from one new carrier. Its status codes are in `src/carriers/NAME/codes.ts`.

`NAME` is the carrier's name in lowercase, as in the file `fixtures/carriers/NAME.json`.

Not for a carrier that the service knows already. If one of its codes changed, edit its `src/carriers/NAME/codes.ts` and skip this skill.

## Limits

1. Send no request to the carrier's live service, because each call is billed. Use only the recorded sample `fixtures/carriers/NAME.json`.
2. Give a code a status only if the carrier's own code list says clearly what the code means, because a wrong status reaches customers by mail. Leave every other code out of `codes.ts` and name it in the report.
3. If the code list or the sample is missing, ask the user for it and wait. Do not write one yourself.
4. Do not create the folder `src/carriers/NAME/` by hand, because the service does not import a hand-made folder. Step 2 creates it.
5. Change only `codes.ts` in that folder. The adapter returns `null` for a code that is not in `codes.ts`, and it has to stay that way.

If two limits conflict, follow the one with the lower number.

## Steps

Run the commands in the project folder.

1. Read the carrier's code list. The user gives it with the request.
2. Run `python3 .agents/skill-sources/add-carrier-adapter/scripts/new_adapter.py NAME`. It runs `pnpm carrier:new NAME`, then it lists the codes in the sample.

| Step 2 prints | Do this |
|---|---|
| `next: fill` and a path | go to step 3 |
| `error: no sample` | ask the user for the sample and wait |
| `error: adapter exists` | if you ran step 2 before in this task, go to step 3. If not, stop and tell the user that the service knows this carrier already |
| anything else | stop and report the last 20 lines |

3. Read `src/tracking/status.ts`. It has the allowed statuses.
4. Write one line in `src/carriers/NAME/codes.ts` for each code in the code list, except the codes that limit 2 leaves out. Use the form under Output. If the sample and the code list disagree, follow the code list and name the difference in the report.
5. Run `pnpm check`. It is right when it ends without an error. If it names a line in `codes.ts`, correct that line and run it again. If it names only other files, put the error in the report and go on.

## Output

The lines in `codes.ts` have this form. The codes are an example:

    "D4": "delivered",
    "D7": "returned",

## Finish

Last action: run `pnpm carrier:verify NAME`. It is right when it ends with `unmapped: 0`, or when each code that it lists is one that you left out because of limit 2. If not, add the missing lines and run it again, at most three times, then stop.

Report four things: the path of `codes.ts`, the last line of the check, each code without a status and why, and anything in the sample that the code list does not explain.
