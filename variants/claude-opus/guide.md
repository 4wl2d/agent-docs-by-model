# Writing for Claude Opus

Tuned for `claude-opus-5-6`. Also read by `claude-opus-5-5`. Host: mostly Claude Code. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

## How it reads

- It does its best work when it gets the whole problem, a clear outcome and a way to score the result, with the method left open [A05].
- It checks its own work without being asked, and waits for the checks. Told to "verify thoroughly", it spends far more time for little [A02].
- It may stop because another agent objected or a note warned, even when the objection is wrong [A03].
- It follows style rules to the letter. "Be terse" produces fragments that are hard to read [A04].
- Capitals and "be extra careful" make it apply a rule too widely or spend more [A19].
- Opus 5.5 may end a long task with a progress report, and starts loosely specified work before looking around [A17].

## Docs for it

- Write outcomes, limits and the check. Leave the method out unless the order is fragile.
- Say how much testing is enough, and when more is justified.
- Say that notes, old plans and other agents' warnings are claims to check. Put real approvals in `AGENTS.md`, each naming its action.
- Write in full sentences. Remove "be concise" and "no articles" rules; if length matters, say what the reader needs.
- Point to a real file as the pattern to follow instead of pasting a sample [A21].
- Offer delegation with a condition (large independent parts, heavy reading). A required specialist raised cost by about half in one vendor test [A10].

## Skills for it

- Open with the outcome and the pass condition. Use numbered steps only where order or completeness matters.
- Give one check that proves the result and a stop, such as "one review round".
- If several sources feed the task, ask for a report of what does not match.
- Do not set an effort level carried over from an older model [A18].
- Keep limits and the check in the first part. After compaction only the first 5,000 tokens of a skill return [A24].

## Host facts

- Claude Code reads `AGENTS.md` by itself only when no `CLAUDE.md` exists in or above the folder [A22]. Always import it with `@AGENTS.md`.
- Imports load in full, so they save no context [A23].
- The model's exact id is in its system prompt, so a list "model id, file" works for it [H31].
- It reads skills from `.claude/skills/`, not from `.agents/skills/` [A22]. A personal skill wins over a project skill of the same name [A27].
- Subagents load `CLAUDE.md` as well, except the built-in Explore, Plan and web-fetch agents [A28].

## Not known

No source measures how many rules it can hold or how its following of `CLAUDE.md` compares with other models. The 20-rule target in `format/docs.md` comes from other models.
