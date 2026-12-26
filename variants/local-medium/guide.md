# Writing for local models of 15B to 80B

Tuned for `Muse-Glimmer-1.5-30B`. Also read by `Qwen3.8-27B` and other local models of about 15B to 80B. Host: any; the facts below cover OpenCode, Hermes and Codex with a local server. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

## How it reads

- Meta advises for Glimmer 1.5: lasting rules first, numbered, with a tie-breaker; then tools with conditions, exact output, a stop condition, and "unknown" for missing evidence [LM-01].
- Its world knowledge is weak: 21% right on one test, with half of the questions declined [LM-09]. Its knowledge ends in February 2026 [LM-08].
- Long sequences often fail. Qwen 3.5 35B dropped sharply by 20 tool steps, mostly by stopping early. Qwen3-Coder-Next held until 30 [LM-17].
- A phase that only plans lowered the pass rate of all four open models tested, among them a 26B and a 32B [LM-19].
- A written warning is not a guard. In one community test Qwen3.8-27B deleted a file marked "Do not delete it" in 5 of 5 runs [LM-14].
- Rules are dropped as they pile up. In a test that included a Qwen 27B and a 35B, 59% to 94% of answers met all of 10 rules, and 35% to 83% met all of 20 [F13].
- Detail helps at this size: on a benchmark of household tasks Qwen3-32B and Gemma 3 27B did best with detailed skills, smaller Gemma models with concise ones [F23].

## Docs for it

- Put the limit whose breach costs most first. Number the limits and say which one wins.
- Keep the notes to about 10 list items, because they count together with the rules in `AGENTS.md` (inference from [F13]).
- Name the action and the path in a limit, and back it with a host permission or a script [LM-14].
- Write facts out: command, flag, version, path. Where you cannot, name the file or the `--help` call that has the answer [LM-09].
- Say "use X when Y". Leave out tool-call syntax and rules such as "explain after each call", because the chat templates set the form of a call [LM-05, LM-12].
- Ask for the first real action, not for a plan [LM-19].
- Give one command for a routine of several steps [LM-17].
- Name the skill for a frequent task in `AGENTS.md`. The one thinking model tested, an 80B, chose the wrong skill in half of the cases of one benchmark [LM-16], and Codex CLI shows only skill names by default [LM-25].
- Do not write "reasoning effort" or "reasoning strength" followed by a colon anywhere, also not inside a sentence. Glimmer 1.5 then ignores the configured effort, if the host puts the text into the first system message [LM-03]. Its template also changes angle-bracket image and video tags and the opening of control tokens [LM-04]. Leave out literal tool-call and thinking tags [LM-12]. These traps hold for `AGENTS.md` too.

## Skills for it

- One job, with well under 20 tool calls [LM-17]. Move a fixed sequence into a script.
- Let the script check its arguments, retry timeouts and print an error that names the fix. Hiding error text lowered success in models up to 8B [LM-18].
- Call the script by its path in `.agents/skill-sources/`, which is the same in every host.
- Write branches as a table: what the output says, what to do.
- Give one literal example of the output. Non-thinking models of 30B and more failed mostly on output format or reasoning [LM-16]. Keep to one or two format constraints for one output, and check more than that with a script (inference from [LM-21]).
- Before a destructive step, print a list, and block everything outside it [LM-14].
- End with a named last action and its right result. Naming it helped one model of five and did not hurt the others [LM-20].
- Design for a 64K window: a short body, one reference at a time, filtered output [LM-27].

## Host facts

- Ollama gives 32K by default at 24 to 48 GiB of video memory and recommends at least 64,000 tokens for agents [LM-27]. Check this before you add rules.
- Meta's launcher starts OpenCode and Hermes at low effort, although the model card recommends high or xhigh for coding [LM-07].
- The stock Qwen3.8-27B template rejects developer messages and the effort name "high" [LM-11]. Kent sends `AGENTS.md` as a developer message [H14], so it needs a template that accepts them (inference).
- Hermes tells Qwen and Muse models to verify [H12], and OpenCode tells Muse models [H23]. The notes only name the command.
- The author of one "turbo" build of Qwen3.8-27B warns of tool-call trouble below Q4_K_M [LM-30]. Use at least that.

## Not known

No study compared Glimmer 1.5 and Qwen3.8-27B as readers. The figures for steps and planning come from other open models. A study of context files with Qwen3-30b-coder found no significant change in task success [LM-23].
