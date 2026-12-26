# Writing for Grok

Tuned for `grok-4.7`. Also read by `grok-4.6`. Host: mostly Grok Build in the terminal; its Agents Window, whose documentation has replaced Cursor's, loads partly different files [H18]. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

## How it reads

- It may announce a step and end the turn without doing it. The vendor's own skills for Grok Build warn of this without naming a version. Their fix: act first, describe afterwards, and ask no permission to start work that was requested [GK-04].
- 4.7 probably reasons too long in single steps (inference). Grok Build has an optional reminder that says to settle a question by running a check [GK-05].
- It always reasons before it answers. For evaluations, the vendor advises stating task, constraints and output format directly [GK-06].
- The vendor calls 4.7 better at checking itself and at long work, and 4.6 better than 4.5 at detailed instructions, without figures [GK-07].
- In a test with long policy documents, Grok 4.5 passed 15.8% of the tasks. Failures that recurred across models: a check skipped, its result ignored, and a report that claimed compliance anyway [ALL-01].

## Docs for it

- Write exact conditions: "when X changes, run Y". Grok Build tells the model to follow project files exactly [GK-03], so it will probably also carry out an outdated command or a broad "always" (inference).
- Give the command that settles a question and the result that means "passed". 4.6 needs that result spelled out; it does 4.7 no harm (inference).
- Say when a turn ends: done, waiting for a decision, or blocked with no other part left to do. A bare "stop when blocked" invites an early end (inference).
- Leave out "think carefully" and "double-check". They ask for reasoning where a command would do.
- Write each fact in one place and point to it from elsewhere. The vendor asks the same of skills [GK-13].
- Tell it to skip Claude's notes, because it loads `CLAUDE.md` too [GK-01].
- Name a file for the state of long work. Plan for a context of 256k tokens, the standard size in the Agents Window. The terminal version lists 500k for 4.6 and no size for 4.7 [GK-08].

## Skills for it

- Open with the outcome, the limits and the proof, then give ordered steps. One workflow per skill [GK-13].
- Write each check as a command and what to do for each result. Ask for output in the report, not for a statement that all is well [ALL-01].
- Say that the request is the go-ahead, and name the few actions that need another one.
- For subagents, describe the task, say whether it may edit, and say to wait for all results. They run in the background by default, and the built-in types cannot be chosen by name [GK-14].
- Number the steps, so that a progress file can refer to them after compaction.
- The skill list shows at most 400 bytes of description. Non-Latin text reaches that sooner [GK-10].
- Write a command as a step. A command embedded in the text with an exclamation mark is not run and stays plain text [GK-11].

## Host facts

- The terminal version loads every `AGENTS.md` and `CLAUDE.md` from the git root to the working folder, `.grok/rules/*.md`, and the rules of Claude Code and Cursor. Deeper files win, files ignored by git are skipped [GK-01], and nothing is cut for length [GK-02].
- Project docs and skills load only in a trusted folder [GK-01, GK-09].
- It reads skills from `.agents/skills/` according to its bundled guide; the online page names only `.grok/skills/` [H21]. `grok inspect` shows what was loaded [H18].
- Do not rely on `model`, `effort` or `allowed-tools` in a skill; the vendor's pages disagree on the first two, and the third restricts nothing [GK-12].

## Not known

No published test covers 4.6 or 4.7 as readers of agent docs. How often 4.7 stops early or reasons too long has not been measured. The rule targets in `format/docs.md` come from tests with other models.
