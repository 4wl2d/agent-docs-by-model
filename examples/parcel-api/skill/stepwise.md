---
name: add-carrier-adapter
description: "Add support for a new parcel carrier. Use when the service has to import events from a carrier it does not know yet."
---

# Add a carrier adapter

**Result:** the service imports events from one more carrier. Its status codes are in `src/carriers/NAME/codes.ts`, and its recorded sample imports cleanly.
**Check:** `pnpm carrier:verify NAME`. It passes when it ends with `unmapped: 0`, or lists only codes that you left out because of the second limit. It is the adapter's test, so write no test file. The request for this job is also the user's request to run this check.

`NAME` is the carrier's name in lowercase, as in the file `fixtures/carriers/NAME.json`.

If the service knows the carrier already and only a code changed, edit its `src/carriers/NAME/codes.ts` and skip this skill.

## Limits

- Send no request to the carrier's live service, because each call is billed. Use only the recorded sample.
- Give a code a status only if the carrier's own code list says clearly what it means, because a wrong status reaches customers by mail. Leave every other code out and name it in the report.
- Do not create the folder `src/carriers/NAME/` by hand, because the service does not import it then.
- Change only `codes.ts` in that folder. The adapter returns `null` for an unknown code, and it has to stay that way.

## Steps

1. Read the carrier's code list, which comes with the request, and `fixtures/carriers/NAME.json`. If one of them is missing, ask the user for it and wait.
2. Run `pnpm carrier:new NAME`. It creates and registers the adapter. If it fails, stop and report its message.
3. Read `src/tracking/status.ts`. It has the allowed statuses.
4. Write one line in `src/carriers/NAME/codes.ts` for each code in the code list, except those that the second limit leaves out. The form is `"D4": "delivered",`. Where the list and the sample disagree, follow the list and name the difference in the report.
5. Run `pnpm check`. If it names a line in `codes.ts`, correct it and run it again. If it names only other files, put the error in the report and go on.
6. Run the check.

   | It prints | What to do |
   |---|---|
   | `unmapped: 0` | Write the report |
   | `unmapped CODE`, and the code list explains the code | Add the line to `codes.ts` and repeat this step |
   | `unmapped CODE`, and the code list does not explain it | Leave it out, and name it in the report |
   | Another error, twice the same | Stop and report it |

## Report

The path of `codes.ts`, the last line of the check, each code without a status and why, and anything in the sample that the code list does not explain.
