> Template. Copy to `.agents/skill-sources/<skill>/hosted-light.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/hosted-light/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only for a skill that the user alone may start, with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name." Delete this line for any other skill.}}

**Input:** {{what has to be there before the start, such as "a version tag"}}.
**Output:** {{the file or text, with its path and format}}.
**Check:** `{{command}}`. It passes when {{what the output shows}}.

Not for {{the nearest task that looks similar}}. For that, {{the alternative}}.

Words in capitals, such as `{{one placeholder used below, such as "VERSION"}}`, stand for the names and paths of your task.

## Limits

- Ask before {{named action}}, because {{effect}}.
- {{The limit whose breach costs most after that}}.

## Steps

1. Run `{{command}}` in {{folder}}. Expected: {{result}}.
2. {{One action}}. Expected: {{result}}.
3. {{The action that Limits names; delete this step if there is none}}. Ask first and wait for a yes. Expected: {{result}}. After a no, stop and report what is ready.
4. Run the check.

## If something is different

- {{Input that is missing}}: {{where to look}}. Not found: ask the user.
- `{{part of an error message}}`: {{what to do}}.
- {{Tool that may fail}} does not work: {{fallback}}.
- {{Simple case}}: skip step {{number}}.
- {{Case that needs more detail}}: read `{{path, such as ".agents/skill-sources/SKILL-NAME/references/FILE.md"}}`.
- The same step fails twice with the same error: stop and report the error.

## Output

```
{{The output, line by line, with placeholders in capitals}}
```

Finished when the check passes and the output is written. If the check cannot run, write "not checked" and why.
