# Parcel API

Tracks parcels for web shops and mails their customers. TypeScript service on PostgreSQL.

## Ask first

- Ask before running `pnpm db:migrate --env staging`; testers share that database. Local migrations need no approval. If it answers `staging is locked`, a test round is running: stop there, even if the migration was approved.
- Ask before changing `packages/contracts/`; three shop clients are generated from it and released on their own schedule.
- Ask before adding a dependency; each one goes through a licence review. Until that is done, `pnpm check` fails with `licence not reviewed`.

## Commands

- Quick check: `pnpm vitest run src/MODULE`. Passes when the last lines show no `failed`.
- Full check: `pnpm check && pnpm vitest run src/MODULE` for every changed module (20 seconds). Passes when both end without an error.
- Full check (if the schema or `src/tracking/` changed): `docker compose up -d db && pnpm test` (4 minutes). Passes when it shows no `failed` and no `skipped`.

## Rules

- Change a parcel's status only through `applyEvent()` in `src/tracking/events.ts`, because it also writes the audit row that billing reads.
- Store times in UTC and format them only in `src/mail/`, because the shops are in four time zones.
- Carrier adapters return `null` for an unknown status code instead of throwing, because one bad row would stop the whole import.
- Every fixed bug and every new endpoint gets a test, because the testers do not repeat old cases.

## Traps

- `src/generated/` is written by `pnpm contracts`; a change there is lost on the next run.
- In this code a "carrier" is a delivery company and a "courier" is a person. Both are tables.
- `pnpm test` also passes without the database, because the database tests are then skipped.

## Where to look

- Supporting a new carrier: the skill `add-carrier-adapter`
- Adding a module: `src/tracking/` shows the usual layout and tests
- Changing the schema: `docs/database.md`
- Changing a customer mail: `docs/mail-texts.md`

## Done

- Every full check that applies has passed.
- A change that a shop can see has a line in `CHANGELOG.md`.
