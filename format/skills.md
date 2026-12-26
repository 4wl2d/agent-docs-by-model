# Skill format

How to write a skill that several models use. It follows the open [Agent Skills specification](https://agentskills.io/specification) and adds one version per model. Rules for one model are in `format/<variant>/guide.md` (in this repository: `variants/<variant>/guide.md`), with a template next to it in `SKILL.md`.

## When a skill is justified

Write one when all three hold:

1. The task comes back, and its order, inputs or format cannot be guessed from the code.
2. There is a source for the procedure: an existing doc, script or skill, or a run that worked.
3. A result can be checked.

Otherwise use something smaller:

- One fact or rule: a line in `AGENTS.md`.
- A fixed series of commands: a script, with one line in `AGENTS.md`.
- General advice such as "review code well": nothing. In a study of 98 public skills, 92 made no measurable difference.

Do not write a skill from imagination. In one benchmark, skills that agents wrote for themselves scored 8 to 12 points below having no skill. The causes found: the skill was never opened, writing it took the place of the work, or wrong claims in it were taken as fact. Run every command in it once, or mark it "not run". Do not run a slow, paid or destructive command just to check it.

Keep three or fewer skills relevant to any one task. The gain fell from about 19 to 10 points when four or more were supplied.

## Files

Sources, one folder per skill:

```
.agents/skill-sources/<skill>/
  contract.md        what every version must achieve
  <variant>.md       a complete SKILL.md for one variant
  scripts/           optional, shared by all versions
  references/        optional, shared by all versions
  assets/, agents/   optional, the same (`agents/openai.yaml` holds settings for Codex)
```

`python3 .agents/tools/sync.py` writes the folders that hosts read:

- A folder read by one variant gets that version as `SKILL.md`.
- A folder read by several gets a short `SKILL.md` that sends each model to `versions/<variant>.md`. Its description is that of the model used most, so keep the descriptions of all versions alike.
- `scripts/`, `references/`, `assets/` and `agents/` are copied along. Any other file stays behind, and `check.py` says so.

Never edit the generated folders. Name each skill in `AGENTS.md` under `Where to look`, with its condition.

## The contract

`contract.md` is the part that all versions share. It states:

- **Outcome.** What exists or is true afterwards.
- **Use when / not when.**
- **Must hold.** Facts, order that matters, limits, actions that need approval.
- **Check.** The command or observation that proves the outcome.
- **Required text.** Optional lines of the form ``- contains: `text` ``. `check.py` fails a version without that text. Use it for commands and paths that must not drift.
- **Missing versions.** ``No version for `variant`: reason``, for a model that should not run this skill.
- **Tried with.** The models that have used it on a real case, and which versions are untested.

Change the contract first, then every version. A version may differ in order, detail, tone and length. It may not differ in outcome, limits or facts.

## Frontmatter

```yaml
---
name: write-release-notes
description: "Write release notes for a tagged version. Use after a tag is created or when asked what changed in a release."
---
```

- `name` equals the folder name: lowercase words joined by hyphens, 64 characters at most, **a verb and an object**. Codex shows the model only names, so the name alone must say what the task is. An existing skill keeps its name, because people call it by that; `check.py` then gives a warning, which goes into the report.
- `name` is unique across personal and project skills. Hosts disagree on which one wins, and some list both.
- `description`: 250 characters at most, in quotes. What it does comes first, then "Use when". The first 57 characters must make sense alone, because Hermes shows no more; Kimi cuts at 250.
- Only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools` are portable. No host reads a field that says which model a skill is for. All versions of a skill have the same fields besides the description.
- One more field is allowed, because losing it would loosen a limit: `disable-model-invocation: true`, for a skill that only the user may start. Claude Code, Cursor and Grok enforce it. For the other hosts, write the limit into the contract and near the top of every version: "Start this skill only when the user asks for it by name." In Codex, `agents/openai.yaml` with `policy.allow_implicit_invocation: false` enforces it.
- A converted skill can have other fields. If one is a limit, it becomes a sentence in the contract and in every version. Name each dropped field in the report.
- Put nothing the model needs only in the frontmatter. Many hosts remove it.

## Body

Every version contains, in the order its variant prefers:

- the outcome and how to check it;
- when to stop or ask;
- what may be skipped, and what to do when a prescribed tool fails;
- the condition for opening each reference file.

Limits: 8,000 bytes for the whole file (Codex cuts some plugin skills there; it loads project skills in full), one level of references, and few requirements on the format of one output: about five for the strongest models, one or two for light and local ones. After compaction Claude Code keeps the first 5,000 tokens of a skill, so limits and checks belong near the top.

Avoid: a bare `$` followed by a digit (Kimi and Grok replace it), inline command output (one host only), host tool names, and fixed paths where a placeholder is meant. The task's own paths and names win over anything in a skill.

## How versions differ

| Level | Shape |
|---|---|
| frontier | Outcome, limits, check. Steps only where order matters |
| standard | The same, plus the main steps, explicit approvals and a definition of done |
| light | One narrow job. Short numbered steps, exact output, one named check, what to do if data is missing |
| local | As light, with the most important limit first, fixed sequences moved into a script, few steps, a named last action |

## Trying it

Run the skill once in a fresh session on a real case, and the same task once without it. Keep the skill if the result is better or the work shorter. If you cannot test with a model, say in the contract which versions are untested.
