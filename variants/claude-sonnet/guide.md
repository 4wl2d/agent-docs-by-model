# Writing for Claude Sonnet

Tuned for `claude-sonnet-5-6`. Also read by older Sonnet versions, which are placed by name only. Host: mostly Claude Code. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

## How it reads

- It follows formatting rules very closely. With a sample prompt meant to reduce Markdown, it almost never used a list unless the user asked [A14].
- It can ask too many questions about a vague request, and it can also make changes or send messages nobody asked for. The vendor's fix is a pair of rules, one for each side. The pair helped less on coding [A15].
- Its reports sometimes leave out important details [A16].
- It may drop a format or persona rule when the user tells it to. A line in the system prompt saying that the rules hold for the whole conversation raised the share of conversations that kept both from about 60% to about 90% [A16].
- When a long session is compacted, it can lose full file paths. With the default summary prompt it remembered just under 80% of them [A16].
- In a test with Sonnet 5, 94% of answers met every rule at 10 rules, 75% at 20 and 24% at 40 [F13].
- In a study with Haiku 4.5 and Sonnet 5, the ordered procedure was the part of a skill that brought the first edit forward most. Recovery advice came second and examples contributed least. The study could not show which part decides success [F25].

## Docs for it

- Write both halves of the pair: finish without asking and name the assumptions, and make the smallest change that does the job. One half alone pushes it toward the other problem (inference).
- Name what it may include without being asked, such as the changelog line that belongs to a change. Otherwise "smallest change" can leave it out (inference).
- Say that a question gets an answer and no edits.
- List what a report has to contain: changes, failures, assumptions, what was not read or tested.
- Ask only for formatting that a person or a tool needs, and say which text the rule covers.
- Say that the notes hold for the whole session, and in the same place that the user's request comes first. The vendor's line was tested against users who argued with a rule. That it also helps in long sessions is an inference.
- Write full paths each time. For long tasks, name a file for progress notes.
- Count the rules in `AGENTS.md` and in the notes together, because they load at the same time. The format allows 35. The test above speaks for staying near 20 (inference from [F13]).

## Skills for it

- Outcome and proof, then the main steps in order. Say what each step leaves behind if that is not obvious.
- After the steps, say what to do when a tool fails or an input is missing. If the text has to be shorter, cut examples first.
- Put approvals into one list, each with its action, and add "ask first" to the step that needs one.
- Describe the wanted output once, as what it should be, not as a list of forbidden forms.
- Repeat a rule that matters late in a long task next to the last step, or have a script check it (inference). With Sonnet 4.6, one tested rule was followed less often the more functions a session had written, an exploratory result [F16].
- Do not ask it to write out its reasoning, which can trigger a refusal. Asking for evidence is fine [A29].
- Keep limits and the proof in the first part. After compaction only the first 5,000 tokens of a skill return [A24].

## Host facts

- Claude Code reads `AGENTS.md` by itself only when no `CLAUDE.md` exists in or above the folder [A22]. Always import it with `@AGENTS.md`.
- The model's exact id is in its system prompt, so a list "model id, file" works for it [H31].
- It reads skills from `.claude/skills/`, not from `.agents/skills/` [A22]. A personal skill wins over a project skill of the same name [A27].
- After compaction, the root `CLAUDE.md` is read from disk again. Nested files return only when a file there is touched [A24].

## Not known

The rule counts and the skill study used Sonnet 5, not 5.6. The vendor tested its texts in system prompts, not in `CLAUDE.md` or `AGENTS.md`.
