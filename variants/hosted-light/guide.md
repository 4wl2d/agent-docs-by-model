# Writing for small hosted models

Tuned for no single model. Read by hosted models that a vendor sells as small or fast and that have no variant here, placed by a word in the id such as `flash`, `mini`, `nano` or `lite`. Kimi K3.2 Flash is one of them. Host: any. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

This guide has the shape of the light level and no family corrections, apart from one line about K3.2 Flash. "Finding corrections" says how to learn what one model does too much or too little.

## How it reads

- Rule count decides a lot. On five models, one of them a Gemini Flash, 59 to 94% of answers met every rule at 10 rules, 35 to 83% at 20, and 9 to 31% at 40 [F13].
- Rules that are lost are mostly left out without a word, and earlier rules hold better in long lists [F15].
- Gemini 3.5 Flash met fewer rules when they stood in prose or tables than in plain text, measured at 40 to 80 rules [F14].
- A skill that works for a strong model can hurt a weak one. In six of eight weak setups it scored below having no skill, and repairing it for the weak model raised the score [F24].
- K3.2 Flash explains too much unless a length or format is given, and it may look at files outside its task [KM-19]. The report form in the notes limits the first (inference). For the second, add a line to its notes that names the folders it stays in, and back it with a permission setting.

## Docs for it

- Give one task at a time: input, steps, output, check, stop.
- Put rules in short bulleted lists, the costliest first. Use tables for facts to look up, not for rules (inference from [F14]).
- Write the steps that a strong model would add by itself, such as the folder to run a command in (inference from [F24]).
- Name the check, what a pass looks like, and what to do when it fails or cannot run.
- Say what to do when information is missing: where to look, when to ask.
- Keep the notes to about 12 list items, because they count together with the rules in `AGENTS.md` (inference from [F13]).
- Leave out general advice. It takes the place of a rule that matters (inference).

## Skills for it

- One narrow job per skill. Split a job that needs judgement, or hand that part back to the user.
- Number the steps. Each has an exact command or action, the result to expect, and what to do on another result.
- Show the output format literally. Add at most one or two further requirements on its form (inference from [LM-21]).
- Say when the skill does not apply and what to do if a tool fails. In a benchmark of 87 tasks, skills did harm where they forced a single route without these [F20].
- Mark placeholders. An agent has copied a sample path from a skill over the path in its task [F21].

## Finding corrections

Run the four probes in `docs/variants.md` of the repository with the model in its usual host. Each failure points to a line to add:

- Many rules fails: cut the rules, and move what a linter can check out of the text.
- The unspoken check fails: use the check section of the `claude-haiku` notes.
- The stop fails: use a permission setting or a hook. Text will not hold it.
- The long sequence fails: move the sequence into a script.

If a correction holds, a stronger model can give this one its own variant with the skill `add-model-variant`.

## Host facts

- What each host loads is in `docs/hosts.md` of the repository. The host matters too: with one model held fixed, the effect of 40 of 98 skills changed sign between two hosts, partly by chance [F22].
- Hermes shows only the first 57 characters of a long skill description [H06].
- Gemini CLI reads `GEMINI.md` and not `AGENTS.md`, unless its settings name the file [H27].

## Not known

How any other model of this group reads. The figures above come from other or older models.
