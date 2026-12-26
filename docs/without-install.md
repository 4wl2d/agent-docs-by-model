# Without an install

For a user who wants only the text of a doc or a skill, in a project that keeps its present setup. `REPO` is a checkout of this repository, `PATH` is the project.

Nothing goes into `.agents/`, and `sync.py` and `check.py` are left out, because they need an installed format.

## Which models

`python3 REPO/tools/agent_docs.py plan --project PATH` prints the variants and writes nothing. If it prints `no sessions here`, take your own variant and that of each other model the user names, or ask for them.

## A doc

1. Read `REPO/format/docs.md`, and for each model `guide.md` and `model-notes.md` in `REPO/variants/<variant>/`.
2. Write the project's facts and rules into `AGENTS.md`.
3. Put the notes for a model where its host reads them, which the table in [hosts.md](hosts.md) shows. If the host has no such place, put them into the answer.

## A skill

1. Read `REPO/format/skills.md`, and for each model `guide.md` and `SKILL.md` in `REPO/variants/<variant>/`.
2. Write the contract and the versions in a new temporary folder.
3. Save each version as `<skill>/SKILL.md` in the skill folder of its host, with its scripts and references next to it. Paths in the text name the new places. If the skill is there already, compare first, and replace it only if git holds it unchanged or the user agrees.
4. If several models read one folder, save only the version for the least capable of them. That is the one with the highest `explicitness` in `REPO/registry/models.json`; with equal values take either.
5. The contract goes into the answer and not into a host folder.
