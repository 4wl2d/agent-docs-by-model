# Writing for Kimi

Tuned for `k3`. Also read by `kimi-for-coding`, an alias that has meant K2.8 Preview since 2026-09-11 [KM-01], and by other Kimi versions, placed by name only. Two do not read it: K3.1 Pro reads `hosted-frontier`, K3.2 Flash reads `hosted-light`. Host: Kimi Code. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

## How it reads

- K3 goes ahead by itself. With a small problem or an unclear request it may take a decision that belongs to the user. The vendor's remedy is explicit limits in `AGENTS.md` or the system prompt [KM-02].
- K3 may skip a required step, add one, or ignore the result of a check. In a third-party test outside coding, about half of its single-run success was left when all five runs had to pass [KM-03].
- Kimi models can repeat the same call. Kimi Code reminds them at 3, 5 and 8 repeats and ends the turn after 12 [KM-18].
- With long policy documents, K3 passed 11.9% of the tasks in one test [ALL-01]. Keep the text that is always loaded short.
- The vendor recommends headings and written-out steps. It says to set a length in bullets or paragraphs, because word counts are followed only roughly [KM-17].
- K3 can become unstable when a session that began with another model is switched to it [KM-05].

## Docs for it

- Put scope first: what belongs to a task, what not to add, and what to do when a request can be read in two ways. Avoid "be proactive" and "use your judgement".
- Give each required step a result that can be seen. Put a rule that has to hold every time into a script or CI (inference from [KM-03]).
- Write project files as facts, commands and limits. Kimi Code presents them as reference data that ranks below the system prompt and the user [KM-08].
- Leave out "verify your work". The host's own prompt asks for build, tests and an honest report [KM-16]. Give what it cannot know: the exact command and its result. Failures that were there before go under `Traps` in `AGENTS.md`, because every model needs them.
- Write a rule for failures as the next action, with a limit on attempts.
- If subagents are wanted, say so and for which work. Without that the host tells it to work directly [KM-15].

## Skills for it

- Use one numbered checklist with a result for each step. The last step reads the list again.
- List what may be changed, what may not, and when to stop and ask.
- Keep the trigger narrow and name a similar request that should not load the skill. The host requires the model to load any skill that matches [KM-12].
- Put a procedure of several steps into a skill. Its text arrives as instructions to follow, which is stronger than `AGENTS.md` [KM-08].
- Give one short example, and only where format matters [KM-17].
- Do not tell the reader to change model or effort during a session. Pass the state through a file to a new session [KM-05].
- Name no model id. A mistyped one silently selects another model [KM-01].
- A subagent sees only its task text and the project's `AGENTS.md`, and the built-in ones cannot start others [KM-15]. Put paths, limits and the form of the answer into the task.

## Host facts

- It loads `.kimi-code/AGENTS.md` and then `AGENTS.md` in each folder from the git root to the working folder, and never `CLAUDE.md` [KM-06]. A file further down is pointed out only when a tool touches that folder [KM-09].
- It warns when all these files together pass 32 KiB, and cuts nothing [KM-07].
- It reads project skills from `.agents/skills/` and `.kimi-code/skills/` at the git root only. A loose `.md` file there counts as a skill [KM-10].
- It cuts a description at 250 characters [KM-12]. In a skill it replaces every dollar sign that is followed by a digit [KM-14].
- Accounts that are signed in may get other system instructions than the published ones [KM-16].

## Not known

No source tests K2.8 Preview as a reader of docs. K3 is marked "retiring soon", and K3.1 Pro is the current flagship [KM-01]. In the vendor's own test with long policies, K3.1 Pro scored above two models of other vendors. That figure cannot be compared with the one for K3 [KM-04]. Whether it needs these limits and checklists is not known, so do not carry them over to its notes without having seen the behaviour.
