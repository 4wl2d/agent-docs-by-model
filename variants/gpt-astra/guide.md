# Writing for GPT Astra

Tuned for `gpt-6.3-astra`. Also read by `gpt-6.2-astra`. Host: mostly Codex. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

## How it reads

- Recipes and detailed guidance written for earlier models, or for Sol and Luna, can lower the quality of its results [oai-01].
- It follows longer instructions better than earlier models and is also more sensitive to them. An unclear or conflicting line in a skill can make it pause and block work early (documented for GPT-6 Astra) [oai-10].
- 6.3 more often goes on after a blocker where it is expected to stop and ask. It failed 29% of the vendor's cases of this kind, against 17% for 6.2. It did better than 6.2 where a workaround was allowed [oai-12].
- Broad "ask first" language can have the opposite effect, so that Astra stops where the user wants it to go on (documented for GPT-6 Astra) [oai-11].
- Codex tells it that a precaution it chose itself or an example it followed is not binding, and that exceptions to requirements in local docs and skills do not automatically need approval [oai-13]. A rule without a reason may therefore be set aside (inference).
- It checks its own work, and reminders to test can cause needless testing (documented for GPT-6 Astra). Codex tells 6.2 to skip new tests unless they are requested, required by the repository or needed for a regression. 6.3 has no such line [oai-16].
- GPT-6 Astra could come back after a first implementation, so completion is defined at the start [oai-15].

## Docs for it

- State outcomes, constraints and the check. Cut general advice on formatting, coding style and frontend design [oai-02]. For 6.2 the Codex prompt already holds rules on code and frontend work [oai-19].
- Name the few failures that end a step, each in one sentence with its reason and what to do then. Say that a denied permission, a blocking hook or a policy message ends the step even if it is not on the list, and that ordinary failures may be worked around. Back a limit that has to hold with a permission setting or a hook (inference from [oai-12]).
- Name safe local work that needs no approval, once.
- Keep required and preferred apart, and give each required rule its reason.
- Say which change needs a new test.
- Give each document a condition, such as "schema changes: `database.md`", instead of a list to read before every edit [oai-09].
- State a rule in one place only, and look for a contradiction before you add one.

## Skills for it

- Open with the outcome and what complete means, including running the result and fixing what fails.
- Number steps only where another order breaks something.
- Put an approval at the step that needs it, with everything prepared before it (inference).
- Say that the user's request wins over the skill [oai-10].
- Keep exact output formats that something else depends on, and drop general format rules, such as a fixed closing summary [oai-02]. Drop reminders to check again [oai-16].
- If the skill writes documents, name the required headings and line forms. Codex's own style rules out contrasts such as "X, not Y", in documents too. It also rules out semicolons and colons before an explanation [oai-29].

## Host facts

- Since version 0.176 Codex shows the model only the names and locations of skills [oai-03]. A skill that a task requires is named in `AGENTS.md` with its condition.
- Codex loads `AGENTS.md` from the project root down to the working folder, none below it [oai-05], and 32 KiB in all [oai-06].
- The text arrives as a user message, so it guides and does not enforce [oai-07].
- Except at the Ultra setting, it starts subagents only if the user, `AGENTS.md` or a skill asks for them [oai-26].
- The default window is 272,000 tokens, smaller than Sol's, and tool output is cut at 10,000 tokens [oai-20].
- Two skills with one name are both listed [oai-22].
- In a project it may edit, Codex's default sandbox still keeps `.git`, `.codex` and `.agents/` read-only, and it refuses to create `.agents/` where there is none [oai-31]. A text that has Astra write to `.agents/` says at that step: ask for approval to run it outside the sandbox, and if that is refused, stop and report. Otherwise it may save the files where no host reads them (inference).

## Not known

None of the studies of context files in the evidence tested a GPT-6 model [oai-30, F12, F16, F17], and no source measures how many rules Astra holds. Codex's prompts come from a server and can change [oai-18].
