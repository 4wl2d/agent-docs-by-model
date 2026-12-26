# Writing for GPT Sol and Terra

Tuned for `gpt-6.2-sol`. Also read by `gpt-6.1-terra`, and by `gpt-5.6-sol` and `gpt-5.6-terra` where they are still offered. Host: mostly Codex. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

## How they read

- OpenAI places Sol at everyday coding and work with several steps, and Terra at narrow fixes, visual work and clear writing. It ranks Terra below Sol for engineering [oai-17].
- Codex's prompt for 6.2 Sol already holds rules on coding style, reuse, scope and command use [oai-19].
- Sol is told to skip new tests unless they are requested, required by the repository or needed for a specific regression. Terra is told to write none for reversible changes with low impact [oai-16].
- If a skill does not explicitly require approval, Terra is told to go ahead within the user's request [oai-14].
- Both are told that exceptions to requirements in local docs and skills do not automatically need approval. Sol is also told that a precaution it chose itself or an example it followed is not binding [oai-13].
- In the vendor's test with an action that the environment had blocked, Terra went on in 30% and Sol in 23% of the cases where it should have stopped, against 17% for 6.2 Astra [oai-12].
- Both are told not to use a skill only because its keywords fit [oai-04].
- Codex's style rules for Sol exclude contrasts such as "X, not Y", in documents too, and also semicolons and colons before an explanation. Terra's prefer connected prose without section headings [oai-29]. That Terra writes project docs this way too is an inference.

## Docs for them

- Write "a new test is required for X" and name the changes, because the host tells both to leave many new tests out.
- Write approvals in so many words: "The user's approval is required before X, because Y." Keep them in one list. For 5.6 Sol, OpenAI warns that repeated approval rules cause needless questions [oai-11].
- Say that a denied permission or a blocking hook ends the step and is reported, because both models may look for another way.
- Give the conventions that the code does not show, and point to one real file as the pattern.
- Say what to do when two instructions disagree (inference).
- Define done with checks that can be observed.
- Leave out general advice on code and commands. In internal runs that OpenAI reports in its GPT-5.6 guide, leaner prompts scored about 10 to 15% higher at lower cost. It does not name the model and calls the numbers directional [oai-27].

## Skills for them

- One job per skill, in a few main steps. Each step has a result that can be seen before the next one starts. This keeps the job in reach of Terra too (inference).
- Put the approval at the step that needs it, and say what to prepare first.
- Give a decision table for the cases that come up, with the condition and the action.
- Name the required headings and line forms if the skill writes documents.
- If the work should be split, write "use subagents" and say what each returns. Except at the Ultra setting, Codex starts them only if the user, `AGENTS.md` or a skill asks [oai-26].

## Host facts

- Since version 0.176 Codex shows the model only the names and locations of skills [oai-03]. A skill that a task requires is named in `AGENTS.md` with its condition.
- Codex loads `AGENTS.md` from the project root down to the working folder, none below it [oai-05], and 32 KiB in all [oai-06]. The text arrives as a user message, so it guides and does not enforce [oai-07].
- The default window of 6.2 Sol and 6.1 Terra is 500,000 tokens, larger than Astra's. Tool output is cut at 10,000 tokens [oai-20].
- Two skills with one name are both listed [oai-22].
- Codex tells them that they are based on GPT-6, without the tier [H31], so "if you are Terra" does not work in the notes (inference).
- Codex's default sandbox keeps `.git`, `.codex` and `.agents/` read-only, and it refuses to create `.agents/` where there is none [oai-31]. A step that writes to `.agents/` says: "Approval is required to run this outside the sandbox. If it is refused, stop and report."
- Since 2026-12-23 Codex moves most threads of 5.6 Sol to 6.2 Sol and of 5.6 Terra to 6.1 Terra. The API is separate from this [oai-28].

## Not known

None of the studies of context files in the evidence tested a GPT-6 model [oai-30, F12, F16, F17]. No source found compares Sol and Terra as readers of the same docs. Codex's prompts come from a server and can change [oai-18].
