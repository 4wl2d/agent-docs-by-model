# Writing for GPT Luna

Tuned for `gpt-6-luna`. Also read by other Luna versions and by GPT mini and nano models, placed by name only. Host: mostly Codex. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

## How it reads

- The vendor places it at bounded, repeatable work where a good result is already known, and ranks it last of its four current tiers for software engineering [oai-17].
- In the version checked last, Codex tells it not to add or run tests unless the user asks for testing or verification [oai-16, oai-18]. A project that says nothing about the check gets none (inference). In a rollout tried on 2026-12-26 it ran no tests "because testing wasn't requested", although the skill called them part of the job, and it wrote the same condition into the shared docs.
- Its Codex prompt has no section on coding style or frontend work. It does cover file links, search, batching and shell quoting [oai-19].
- Codex tells it that the user's instruction comes before skills and files, and that an exception to a rule in a file does not always need approval [oai-13]. A rule without a reason is easy to set aside (inference).
- When a skill makes it pause, it has to name the skill and summarise the instruction for the user [oai-14].

## Docs for it

- Write the check as a requirement of the project and as the request to test: the command, what a pass looks like, and that it also holds when the task does not mention tests. "Test where useful" is not a request (inference). In a skill that needs tests, say that the request for the job is also the user's request to test.
- Say when a new test is needed. Otherwise it will add none.
- State the coding conventions that matter here: reuse, scope, a file to use as the pattern. Leave out advice on search and shell commands, which its host gives.
- Say what to do when a value is missing: where to look, and when to ask.
- Write each stop as one full sentence with the action and the reason, so that it can be passed on to the user as it is.
- Say that `AGENTS.md` is already loaded. GPT-5.1 mini spent steps on finding and reading context files again [F09]. Whether Luna does is not known.
- Keep the notes to about 12 list items. They count together with the rules in `AGENTS.md`, and models drop more rules as the number grows (inference from [F13]).
- Say nothing about delegation unless you want it. Codex starts subagents only after a direct request or an instruction in `AGENTS.md` or a skill [oai-26].

## Skills for it

- One bounded job: input, output with its exact format, a rule for missing data, a stop condition. Beyond the format that you show, add at most one or two requirements on the form of the output (inference from [LM-21]). Give work that needs judgement to a stronger model, or hand that part back to the user.
- Say that the check belongs to the skill and runs without a separate request.
- Write the steps that a stronger model would add by itself. Skills made for a strong model scored below having no skill in six of eight weak setups, and adding what was missing helped [F24].
- If it writes documents, give the headings and the format literally. Its host prompt has its own style rules, such as no framing by contrast [oai-29].
- Name the skill in `AGENTS.md` with the condition for using it. Codex shows skill names without descriptions [oai-03] and tells the model not to pick a skill by keywords alone [oai-04].
- Keep each file well under 10,000 tokens, because longer output is cut [oai-20].

## Host facts

- Codex loads `AGENTS.md` from the repository root down to the working directory, and nothing below it [oai-05]. All files together share 32 KiB, spent from the root down [oai-06].
- It loads no project `AGENTS.md` in a project marked untrusted [oai-07]. A skill therefore repeats the one or two limits it depends on (inference).
- Skills come from `.agents/skills/`. Two skills with one name can both appear [oai-22].
- In a project it may edit, Codex's default sandbox still keeps `.git`, `.codex` and `.agents/` read-only, and it refuses to create `.agents/` where there is none [oai-31]. If a step writes to `.agents/`, say in the step what a refusal looks like (the tools print "write refused"), that the next action is to ask for approval to run the step outside the sandbox, and that a no means stop and report.

## Not known

- How well a check required by the project holds against the host's instruction. This wording is an inference and was not measured.
- How many rules it can hold. The rule targets in `format/docs.md` come from tests with other models.
- Whether Codex keeps its line about tests. The prompts come from the vendor's server, and an earlier copy from the same day did not have the line [oai-18]. The check section of the notes does no harm without it (inference).
