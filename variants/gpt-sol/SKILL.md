> Template. Copy to `.agents/skill-sources/<skill>/gpt-sol.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/gpt-sol/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only for a skill that the user alone may start, with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name." Delete this line for any other skill.}}

**Outcome:** {{what exists or is true afterwards}}.
**Done when:** `{{command}}` {{and what it shows when the result is right}}, and {{second condition, if there is one}}.

Not for {{the nearest task that looks similar}}; use {{the alternative}}.

## Limits

- {{Only step NUMBER needs, or No step needs}} the user's approval.
- {{Fact, format or limit that has to be exact}}, because {{what breaks otherwise}}.
- A new test is {{required for these changes, or not part of this skill}}.

## Steps

1. {{Action with its exact command or file}}. Result: {{what can be seen now}}.
2. {{Action}}. Result: {{what can be seen now}}.
3. {{Named action; delete this step if none needs approval}}. The user's approval is required before this step, because {{effect}}. Have {{what can be done first}} ready, then ask once. Result: {{what can be seen now}}.
4. Run the check under "Done when".

For {{the simple case}}, skip step {{number}}.

## If something does not fit

| Case | Do this |
|---|---|
| The user's request differs from this file | Follow the request |
| {{Two sources disagree}} | {{which one wins, and what to report}} |
| {{The prescribed tool fails}} | {{fallback, or stop and report}} |
| A permission, a hook or a policy refuses a step | Stop that step and report it. Do not reach the same effect another way |
| {{Data is missing}} | {{default, or ask}} |

Read `references/{{file}}` if {{condition}}.

## Report

{{Required parts of the report, in order}}, the outcome of the check, and what was not checked.
