# Parcel API

Tracks parcels for web shops and mails their customers. TypeScript service on PostgreSQL.

## Ask first

- Ask before running `pnpm db:migrate --env staging`; testers share that database. Local migrations need no approval. If it answers `staging is locked`, a test round is running: stop there, even if the migration was approved.
- Ask before changing `packages/contracts/`; three shop clients are generated from it and released on their own schedule.
- Ask before adding a dependency; each one goes through a licence review. Until that is done, `pnpm check` fails with `licence not reviewed`.

## Commands

- Tests of one module: `pnpm vitest run src/tracking`
- Types and lint: `pnpm check` (20 seconds)
- All tests: `pnpm test` (4 minutes, needs `docker compose up -d db`)

## Rules

- Change a parcel's status only through `applyEvent()` in `src/tracking/events.ts`, because it also writes the audit row that billing reads.
- Store times in UTC and format them only in `src/mail/`, because the shops are in four time zones.
- Carrier adapters return `null` for an unknown status code instead of throwing, because one bad row would stop the whole import.
- Every fixed bug and every new endpoint gets a test, because the testers do not repeat old cases.

## Traps

- `src/generated/` is written by `pnpm contracts`; a change there is lost on the next run.
- In this code a "carrier" is a delivery company and a "courier" is a person. Both are tables.
- `pnpm test` passes without the database, because the database tests are then skipped. Look for "skipped" in the output.

## Where to look

- Supporting a new carrier: the skill `add-carrier-adapter`
- Adding a module: `src/tracking/` shows the usual layout and tests
- Changing the schema: `docs/database.md`
- Changing a customer mail: `docs/mail-texts.md`

## Done

- The tests of every changed module and `pnpm check` pass.
- `pnpm test` passes with no skipped database tests, if the schema or `src/tracking/` changed.
- The report says what changed, which commands ran with their result, and what was not checked.
