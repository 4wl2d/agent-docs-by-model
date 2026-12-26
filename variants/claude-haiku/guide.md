# Writing for Claude Haiku

Tuned for `claude-haiku-5-5`. Also read by older Haiku versions, placed by name only. Host: mostly Claude Code. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

## How it reads

- At low effort with a long prompt it is more likely to skip a search, stop early or skip a check. The vendor advises medium effort for most work, and high for longer agent tasks and for following instructions strictly [A11].
- At low or medium effort it sometimes reports a code change as done without running a check. The vendor's fix is to name the real check, to say that a syntax check alone does not count, and to say what to do if the check cannot run [A12].
- Prompts over 100,000 tokens cost five times as much per token, and Claude Code compacts its sessions only near 400,000 [A13].
- Haiku 4.5 met every rule in 85% of answers at 10 rules, 59% at 20 and 12% at 40 [F13].
- Haiku 4.5 copied a file location from a skill's template over the path that the task gave [F21].

## Docs for it

- Give the exact check command, what a pass looks like, and the fallback. This is the opposite of the advice for Opus, which needs a ceiling on checking.
- Name the conditions for ending and the few valid reasons to stop earlier.
- Ask for a search before the first edit, and say what to search for (inference from [A11]).
- Keep the loaded text short. Its notes add to the rules in `AGENTS.md`, so a line in the notes has to change what it does (inference from [F13]).
- Say which file owns a behaviour if the names do not show it. In a study with Haiku 4.5, skills helped mainly by leading it to the file to fix, and most of them also stated the fix [F25].
- No capitals for emphasis [A19]. Do not ask it to write out its reasoning, because that can trigger a refusal. Ask for the result and the evidence [A29].

## Skills for it

- Split a large job into narrow skills.
- Put effort into the ordered steps first and into examples last. The study ranked the steps first, recovery advice second and examples last, by how the runs went, because the success rates did not differ clearly. A check gave the most for its length, but only where it could run [F25]. For Haiku put the check second, because it skips checks (inference from [A12]).
- End with the check and with the words to use when it did not run.
- Mark placeholders, and say that the paths in the task win.
- Name the files to read. Do not send it to a whole folder of references.
- Keep limits and the check near the top. After compaction only the first 5,000 tokens of a skill return [A24].
- Effort is a setting of the host. For a skill with many steps, tell the user to choose medium or high [A11].

## Host facts

- Claude Code reads `AGENTS.md` by itself only when no `CLAUDE.md` exists in or above the folder. It reads skills from `.claude/skills/`, not from `.agents/skills/` [A22].
- An `@` import loads in full, so it saves no context [A23].
- As a subagent it loads `CLAUDE.md` too, except in the built-in Explore, Plan and web-fetch agents [A28]. Repeat the one or two rules that matter in the task for those.
- Haiku 4.5 gets the long system prompt of Claude Code, and newer models get the short one [A20].

## Not known

The rule counts were measured on Haiku 4.5. No source gives them for 5.5.
