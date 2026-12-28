# Skill format

How to write a skill that several models use. It follows the open [Agent Skills specification](https://agentskills.io/specification) and adds one version per grade of model. How to write for a grade stands at the top of its template, `skill/<grade>.md` next to this file.

## When a skill is justified

Write one when all three hold:

1. The task comes back, and its order, inputs or format cannot be guessed from the code.
2. There is a source for the procedure: an existing doc, script or skill, or a run that worked.
3. A result can be checked.

Otherwise use something smaller:

- One fact or rule: a line in `AGENTS.md`.
- A fixed series of commands: a script, with one line in `AGENTS.md`.
- General advice such as "review code well": nothing. In a study of 98 public skills, 92 made no measurable difference [F21].

Do not write a skill from imagination. Skills that agents wrote for themselves scored 8 to 12 points below having no skill [F19]. Run every command in it once, or mark it "not run". Do not run a slow, paid or destructive command just to check it.

Keep three or fewer skills relevant to any one task. The gain fell from about 19 to 10 points when four or more were supplied [LM-15].

## Files

```
.agents/skill-sources/<skill>/
  outcome.md         a complete SKILL.md for one grade of model
  stepwise.md        the same for the next one
  scripted.md        the same for the last one
  scripts/           optional, shared by all versions
  references/        optional, shared by all versions
  assets/, agents/   optional, the same (`agents/openai.yaml` holds settings for Codex)
```

| Version | Its reader works out alone | So the text adds |
|---|---|---|
| `outcome` | the method, the checks, the way out of a failure | result, proof, limits, and facts that no file shows |
| `stepwise` | one written step at a time, also over a long list | every step with its exact command and expected result, and what to do on any other result |
| `scripted` | one change or one decision at a time | a script for every fixed sequence, and a named last action |

- Write only the grades in use. In `.agents/agent-docs.json`, `hosts` lists the variants in use and `registry` has the grade of each. `check.py` names a version that is missing.
- The strongest version is the reference. The others have the same result, limits, facts and commands, and add what their readers need. Change the reference first. If a weaker version needs a fact that the reference lacks, add it to both.
- If a job is too hard for a grade, its version says only: "This skill has no version for your model: REASON. Tell the user, and stop."
- A file named after a variant, such as `gpt-luna.md`, replaces the grade's version for that model. Write one only if a trial showed that the grade's version fails with it.

`python3 .agents/tools/sync.py` writes the folders that hosts read. If all readers of a folder use one version, it becomes the `SKILL.md`. Otherwise a short `SKILL.md` sends each model to its file, with the description of the version used most, so keep the descriptions alike. Never edit the generated folders. Name each skill in `AGENTS.md` under `Where to look`, with its condition.

## Frontmatter

```yaml
---
name: write-release-notes
description: "Write release notes for a tagged version. Use after a tag is created or when asked what changed in a release."
---
```

- `name` equals the folder name: lowercase words joined by hyphens, 64 characters at most, **a verb and an object**. Codex shows the model only names [H05], so the name alone must say what the task is. An existing skill keeps its name, because people call it by that; `check.py` then gives a warning, which goes into the report.
- `name` is unique across personal and project skills. Hosts disagree on which one wins, and some list both [F05].
- `description`: 250 characters at most, in quotes. What it does comes first, then "Use when". The first 57 characters must make sense alone, because Hermes shows no more [H06]. Kimi cuts at 250 [KM-12].
- Only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools` are portable [F02]. All versions of a skill have the same fields besides the description.
- One more field is allowed, because losing it would loosen a limit: `disable-model-invocation: true`, for a skill that only the user may start. Claude Code and Grok enforce it, and Cursor has the field too [A27, GK-12, H20]. For the other hosts, write near the top of every version: "Start this skill only when the user asks for it by name." In Codex, `agents/openai.yaml` with `policy.allow_implicit_invocation: false` enforces it [oai-25].
- A converted skill can have other fields. If one is a limit, it becomes a sentence in every version. Name each dropped field in the report.
- Put nothing the model needs only in the frontmatter. Most hosts with an activation tool of their own remove it [F05].

## Body

The rules for a line in `docs.md` hold here too. In addition:

- 8,000 bytes at most for the whole file, because Codex cuts some skills there [oai-24]. One level of references, each with the condition for opening it.
- Limits and the check belong near the top. After compaction Claude Code keeps only the first 5,000 tokens of a skill [A24].
- Say when the skill does not apply and what may be skipped. Skills that hurt had one "correct" way and no way around it [F20].
- A skill repeats a limit that it depends on, because `AGENTS.md` and the notes are not loaded everywhere [oai-07].
- Avoid a bare `$` followed by a digit, which Kimi and Grok replace [KM-14], inline command output, which Grok passes on as plain text [GK-11], host tool names, and fixed paths where a placeholder is meant.

## Trying it

Use the skill once in a fresh session on a real case, and do the same task once without it. Keep the skill if the result is better or the work shorter. Say in the report which versions were not tried.
