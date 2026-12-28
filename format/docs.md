# Agent docs format

How to write the files that coding agents load in a project. It holds for any stack. `AGENTS.md` is written once for all models. How a model should work with it stands in notes that nobody has to write.

## The files

| File | Holds | Read by |
|---|---|---|
| `AGENTS.md` | Facts and rules of the project, true for every model | every host |
| `AGENTS.md` in a subfolder | What differs in that folder | hosts that load nested files, and agents sent there by the root file |
| `.agents/models/<variant>.md` | How this model works best: approvals, checks, stopping, the report. The same in every project; `install` writes and renews it | that model only |
| `CLAUDE.md` | An import of `AGENTS.md` and of the notes; lines about features of Claude Code | Claude Code |
| Existing docs, such as `docs/architecture.md` | What only some tasks need | whoever `Where to look` sends there |

A fact is written once, in `AGENTS.md` or in the doc that it points to. Leave the notes as they are. If an agent needs a correction in this project, the correction is a fact or rule and belongs in `AGENTS.md`. `install` does not renew notes that were edited.

When texts disagree, this order holds: the user's request, the nearest `AGENTS.md`, the root `AGENTS.md`, a skill in use, the notes. A skill or a note cannot loosen `Ask first`.

## What earns a line

Keep a line only if both answers are no:

1. Can the agent learn this from the code, the README or a manifest file in the time it takes to read the line?
2. Can a linter, test, hook or permission setting enforce it?

Usually kept: the exact command that proves a change works, the cost of a slow command, a dependency that nothing in the code mentions, a rule that breaks with common practice, an action that needs approval.

Usually cut: folder tours, architecture summaries that repeat the README, "write clean code", advice on tools the agent already knows, the story of an old mistake, a description of how to work, because the notes have it.

Agents do follow these files [F09], so a needless line causes needless work. Studies found no reliable gain in task success from such files [F08, F11]. The gain is in followed conventions and correct commands.

A limit that must hold, whatever the model, is a permission setting, a hook or a check in a script. A written warning is no guard: strong models passed one too [LM-14, F35].

## Sections of AGENTS.md

Use these headings in this order. `Commands` and `Done` are required. Leave out any other section that would be empty. A repository whose main use is a set of skills may start with a section that sends each request to its skill.

1. **Title and one sentence.** What the project is. Add the stack only if there is no README.
2. **Ask first.** Actions that need the user's go-ahead, and failures that have to end the work, such as a refused production permission. Name the action and its effect: "Ask before running `make migrate-prod`; it changes customer data", not "be careful with production". Say what is allowed although it looks risky: "Local migrations need no approval."
3. **Commands.** The notes send every model to two kinds of lines, so these have a fixed form:

       - Quick check: `npm test -- FILE`. Passes when the last line says `0 failed`.
       - Full check: `npm run verify`. Passes when it ends with `all checks passed`. If the database is missing: `npm run types`.

   `Quick check` is what to run after each change. Leave it out if the full check is quick. `Full check` is what has to pass before the work is reported. Each may stand there more than once with a condition: "Full check (if the schema changed)". Then come other commands, one line each: what it does, the exact command, its cost if that matters. If the project has no check, write "No check command yet. Add it here with the first test."
4. **Rules.** Conventions that the code does not show. Each has a scope and a reason. When a change needs a new test is a rule only if the project says so.
5. **Traps.** Facts that surprise people: generated files, two services with one name, a test that passes because it was skipped, a folder too large to search.
6. **Where to look.** A condition, then a file or skill: "Changing the schema: `docs/database.md`", "Adding a module: `src/orders/` shows the usual layout", "Tagging a version: skill `write-release-notes`". List every nested `AGENTS.md`, because some hosts never load them [H14], and every skill of the project, because Codex shows a model only the names of skills [H05]. For a skill that only the user may start, the condition is "only when the user asks for it by name".
7. **Done.** What can be seen when the work is finished, besides the full check.
8. **Model notes.** Written by `sync.py` between two markers. Do not edit it.

## How to write a line

The weakest model that reads the file has to understand each line in one way, and no line may hold back the strongest.

- State each rule once, in a full sentence, in plain words. Repeated approval rules cause needless questions [oai-11].
- Put the exception inside the rule. "Ask before deleting a migration" works. "Never delete migrations" with an "except…" further down does not, because some models apply the first sentence as written [A06].
- Give the reason when the rule is not obvious. Models use it to decide where the rule stops, and a rule without one is easily set aside.
- Say what to do. Use "do not" for a limit that the positive form leaves open.
- No capitals or words such as "critical" for emphasis. Models then apply the rule too widely [A19].
- No request to think harder or to write out reasoning. Effort is a host setting, and written-out reasoning can lead to a refusal [A29].
- No persona and no ownership ("you are the maintainer"). It widens the changes that some models make, and a second line does not undo that [A09].
- No "be brief" for all writing. Some models then write fragments [A04]. Say what the reader needs.
- Describe an action without naming a host's editing or shell tool.
- Mark an example as an example. Agents have copied sample paths over those of the task [F21].
- List only commands that work, because agents run them. Write "not run" and the reason next to one that you could not try.

## Limits

| Limit | Target | Reason |
|---|---|---|
| Rules in the root file (items under Ask first, Rules and Traps) | 15 | The notes add up to 12. In a test on five models the share of answers that met every rule fell from 0.59–0.94 at 10 rules to 0.35–0.83 at 20 and 0.09–0.31 at 40 [F13] |
| Root file | 150 lines, 12,000 characters | Hermes drops the middle of a file over 20,000 characters when the model's window is small [H08] |
| Nested file | 8,000 characters | It has to be readable alone |
| All `AGENTS.md` files on one path | 32 KiB | Codex stops reading there, and the nested files are cut first [oai-06] |

Put the rules whose breach costs most at the top, because a host that cuts a long file keeps its start. If there are more rules than the target, move those of one folder into a nested file and let a tool enforce what it can. Do not delete a true rule to reach a number. Models mostly drop a rule without saying so.

## Words that break a host

- Hermes replaces a whole file that looks like a prompt attack [H11]. Do not quote attack phrases, even as a warning, and do not show a command that prints an `.env` file. `check.py` finds these.
- Muse Glimmer 1.5 ignores the configured effort if "reasoning effort" or "reasoning strength" followed by a colon stands anywhere in the first system message, where some hosts put the docs [LM-03]. Its template also rewrites angle-bracket image and video tags and the opening of control tokens [LM-04]. Write placeholders as `IMAGE_PATH`.

## Updating existing docs

- Before you change a doc that git does not hold as it is now (no git, or `git status --short --ignored FILE` prints a line), copy it to a new temporary folder and name the copy in the report. `install` does this for `AGENTS.md` and `CLAUDE.md` and prints the folder.
- Keep every rule that is still true. Move it to its section, shorten it, and merge duplicates.
- These are not rules of the project and go, named in the report: a persona, a request for more thinking, general advice such as "write clean code", and a description that repeats the README or the folder names.
- Check a doubtful line against the code before removing it. List each removed line with its reason in the report.
- Text between markers of another tool belongs to that tool. Leave it in place.
- If `CLAUDE.md` holds project facts, move them to `AGENTS.md`, so that other hosts see them too. A line about a feature of Claude Code, such as plan mode, stays below the marked block, word for word. As a rule for every model it would bind hosts that lack the feature. If there is no marked block, because Claude Code is not among the hosts, leave `@AGENTS.md` in `CLAUDE.md` or delete the file if nothing else is left.
- If a deleted line leaves a heading, an introduction or a reference without its content, delete that too.
