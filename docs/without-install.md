# Without an install

For a user who wants only the text of a doc or a skill, in a project that keeps its present setup. `REPO` is a checkout of this repository, `PATH` is the project.

Nothing goes into `.agents/`, except a skill for a host that reads `.agents/skills/`, and `sync.py` and `check.py` are left out, because they need an installed format.

## Which models

`python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants and writes nothing. If it prints `no sessions here`, take your own model and each other one the user names, or ask. `python3 REPO/tools/agent_docs.py which --model ID` prints the variant, the grade and the working notes of a model.

## A doc

1. Write the project's facts and rules into `AGENTS.md` as `REPO/format/docs.md` says.
2. Put the working notes that `which` printed where the host of that model reads them. Claude Code: in `CLAUDE.md`, below a line `@AGENTS.md`. Grok: `.grok/rules/model-notes.md`. Kimi: `.kimi-code/AGENTS.md`. Every other host: into the answer.

It is finished when `Commands` and `Done` are filled, and each command in it ran once or is marked "not run". Say in the report that the format check was not run, because it needs an install.

## A skill

1. Read `REPO/format/skills.md`, and for each grade the template `REPO/format/skill/<grade>.md`.
2. Write the versions in a new temporary folder.
3. Save each version as `<skill>/SKILL.md` in the skill folder of its host, with its scripts and references next to it. Paths in the text name the new places. If the skill is there already, compare first, and replace it only if git holds it unchanged or the user agrees.
4. If models of several grades read one folder, save only the version for the weakest of them. The order is `outcome`, `stepwise`, `scripted`.
