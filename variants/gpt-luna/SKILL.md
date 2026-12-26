> Template. Copy to `.agents/skill-sources/<skill>/gpt-luna.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/gpt-luna/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only for a skill that the user alone may start, with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name." Delete this line for any other skill.}}

**Input:** {{what has to be there before the start, such as "a version tag"}}.
**Output:** {{the file or text, with its path and format}}.
**Check:** `{{command}}`. It passes when {{what the output shows}}. The check is part of this skill. Run it without a separate request.

Not for {{the nearest task that looks similar}}. For that, {{the alternative}}.

Words in capitals, such as `{{one placeholder used below, such as "VERSION"}}`, are placeholders. The names and paths of your task go there.

## Limits

- Ask the user before {{named action}}, because {{effect}}. Everything else in this skill needs no approval.
- {{Fact or format that has to be exact}}, because {{what breaks otherwise}}.

## Steps

1. Run `{{command}}` in {{folder}}. Expected: {{result}}.
2. {{One action}}. Expected: {{result}}.
3. {{The action that Limits names; delete this step if there is none}}. Ask first and wait for a yes. Expected: {{result}}. After a no, stop and report what is ready.
4. Run the check.

## Missing data and errors

| What you see | What to do |
|---|---|
| {{Input that is missing}} | {{where to look; if it is not there, ask the user}} |
| {{Field that has no value}} | Write {{the exact text, such as "unknown"}}. Do not make up a value |
| {{Part of an error message}} | {{what to do}} |
| {{The simple case}} | Skip step {{number}} |
| {{The case that needs more detail}} | Read `{{path, such as ".agents/skill-sources/SKILL-NAME/references/FILE.md"}}` |
| The check cannot run | Write "not checked" and the error message in the report |
| The same step fails twice with the same error | Stop and report the error |

## Output format

```
{{The output, line by line, with placeholders in capitals}}
```

Stop when the output is written and the check passes. Do not start related work.
