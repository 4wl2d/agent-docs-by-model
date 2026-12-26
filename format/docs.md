# Agent docs format

How to write the files that coding agents load in a project. It applies to any stack and any model. Rules for one model are in `format/<variant>/guide.md` (in this repository: `variants/<variant>/guide.md`).

## The files

| File | Holds | Read by |
|---|---|---|
| `AGENTS.md` | Facts and rules of the project, true for every model | every host |
| `AGENTS.md` in a subfolder | What differs in that folder | hosts that load nested files, and agents sent there by the root file |
| `.agents/models/<variant>.md` | How one model should work here: autonomy, checks, stopping, delegation, reporting | that model only |
| `CLAUDE.md` | An import of `AGENTS.md` and of the Claude notes | Claude Code |
| Existing docs, such as `docs/architecture.md` | Everything needed only for some tasks | whoever `Where to look` sends there |

A fact is written once, in `AGENTS.md` or in the doc it points to. The model notes never change a fact. They repeat one kind only: the check commands, because some models skip a check that their own notes do not name. `check.py` warns if notes name a command that `AGENTS.md` does not have.

Order when texts disagree: the user's request, then the nearest `AGENTS.md`, then the root `AGENTS.md`, then a skill in use, then the model notes. A skill or a note cannot loosen `Ask first`.

## What earns a line

Keep a line only if both answers are no:

1. Can the agent learn this from the code, the README or a manifest file in the time it takes to read the line?
2. Can a linter, test, hook or permission setting enforce it?

Usually kept: the exact command that proves a change works, the cost of a slow command, a dependency that nothing in the code mentions, a rule that breaks with common practice, an action that needs approval.

Usually cut: folder tours, architecture summaries that repeat the README, "write clean code", advice on tools the agent already knows, the story of an old mistake.

Agents do follow these files, so a needless instruction causes needless work. Studies of context files found no reliable gain in task success; the gain is in followed conventions and correct commands. On cost they disagree: one found about 20% more, one found shorter runs, one found no difference.

## Sections of AGENTS.md

Use these headings in this order. `Commands` and `Done` are required. Leave out any other section that would be empty. A repository whose main use is a set of skills may start with a section that sends each request to its skill.

1. **Title and one sentence.** What the project is. Add the stack only if there is no README.
2. **Ask first.** Actions that need the user's go-ahead. Name the action, not a category: "Ask before running `make migrate-prod`; it changes customer data", not "be careful with production". Say what is allowed without asking if an agent would otherwise hesitate. A failure that has to end the work, such as a refused production permission, goes here too.
3. **Commands.** One line per task: what it does, the exact command, and its cost or condition if that matters. Give the narrow command (one module, one test) before the full one. If the project has no check yet, write "No check command yet. Add it here with the first test." and leave the check out of the model notes.
4. **Rules.** Conventions the code does not show. Each has a scope and a reason.
5. **Traps.** Facts that surprise people: generated files, two services with the same name, a test that needs a running database.
6. **Where to look.** A condition and a file or skill: "Changing the schema: `docs/database.md`", "Tagging a version: skill `write-release-notes`". List every nested `AGENTS.md`, because some hosts never load them, and every skill of the project, because Codex shows a model only the names of skills. For a skill that only the user may start, the condition is "only when the user asks for it by name".
7. **Done.** What has to be true before the work is reported as finished, as things that can be observed.
8. **Model notes.** Written by `sync.py` between two markers. Do not edit it.

## How to write a line

- State each rule once, in a full sentence, in plain words.
- Put the exception inside the rule. "Ask before deleting a migration" works; "never delete migrations" plus a later "except…" does not, because some models apply the first sentence as written.
- Give the reason when the rule is not obvious. Models use the reason to decide where the rule stops.
- Say what to do, and use "do not" for a limit that the positive form leaves open.
- No capitals or words such as "critical" for emphasis. Current models then apply the rule too widely.
- No request to think harder or to write out reasoning. Effort is a host setting.
- No persona ("you are the maintainer"). It widens the changes some models make.
- Do not name a host's editing or shell tool. Describe the action.
- Mark an example as an example. Agents have copied sample paths over the paths in the task.
- Commands in the file will be run. List only commands that work, and write "not run" next to one you could not try.

## Limits

| Limit | Target | Reason |
|---|---|---|
| Rules in the root file (items under Ask first, Rules and Traps) | 20 | In a 2026 test on five models, the share of answers that met every rule fell steeply between 20 and 40 rules |
| Those rules and one model's notes together | 35 | They load at the same time, so they count at the same time. Light and local models need fewer |
| Root file | 150 lines, 12,000 characters | Claude Code advises under 200 lines; Hermes drops the middle of a file over 20,000 characters when the model's window is small (up to about 83,000 tokens) |
| Nested file | 8,000 characters | Hermes's own advice; the file also has to be readable alone |
| All `AGENTS.md` files on one path | 32 KiB | Codex stops reading there, and the nested files are cut first |
| Model notes | 60 lines, 6,000 characters | They load in every session, and hooks in Claude Code cut text at 10,000 characters |

Put the rules whose breach costs most at the top, because a host that cuts a long file keeps its start. Models mostly drop a rule without saying so. In very long lists (about 150 rules) the later ones go first; at 20 rules the studies saw no clear effect of position.

## Words that break a host

- Hermes replaces a whole file that looks like a prompt attack. Do not quote attack phrases, even as a warning, and do not show a command that prints an `.env` file. `check.py` finds these.
- Muse Glimmer 1.5 ignores the configured effort if "reasoning effort" or "reasoning strength" followed by a colon stands anywhere in the first system message, where some hosts put the docs. Its template also rewrites angle-bracket image and video tags and the opening of control tokens. Write placeholders as `IMAGE_PATH`.

## Updating existing docs

- Before you change a doc that git does not hold as it is now (no git, or `git status --short --ignored FILE` prints a line), copy it to a new temporary folder and name the copy in the report. `install` does this for `AGENTS.md` and `CLAUDE.md` and prints the folder.
- Keep every rule that is still true. Move it to its section, shorten it, and merge duplicates.
- These are not rules of the project and go, named in the report: a persona, a request for more thinking, general advice such as "write clean code", and a description that repeats the README or the folder names.
- Check a doubtful line against the code before removing it. List removed lines, each with a reason, in the report.
- Text between markers of another tool belongs to that tool. Leave it in place.
- If `CLAUDE.md` holds project facts, move them to `AGENTS.md`, so that other hosts see them too. A line about a feature of Claude Code, such as plan mode, stays below the marked block, word for word. Reworded as a rule for every model, it would bind hosts that lack the feature or use it differently. If there is no marked block, because Claude Code is not among the hosts, leave `@AGENTS.md` in `CLAUDE.md` or delete it if nothing else is left.
- If a line you delete leaves a heading, an introduction or a reference without its content, delete that too.
