<!--
Template. Copy it to `.agents/skill-sources/SKILL-NAME/stepwise.md`, delete this comment, fill the slots and delete what does not apply.

The reader follows a long written list, but leaves out what the list does not say [F24], skips a required step in some runs [KM-03], and may report the work as done without a check [A12]. In addition to what the outcome version says, write:
- Every step, also the ones that a strong model would add by itself. Each has one action, the exact command and the expected result.
- Each approval twice: under the limits and at its step.
- For each likely other result, what to do. Never leave the choice open.
- The exact form of the output, with at most two more requirements on it [LM-21].
- One narrow job. Hand a part that needs judgement back to the user.
- Mark placeholders, because readers have copied sample paths over those of the task [F21].
-->
---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name."}}

**Input:** {{what has to be there before the start, such as "a version tag"}}.
**Output:** {{the file or text, with its path}}.
**Check:** `{{command}}`. It passes when {{what the output shows}}. The request for this job is also the request to run this check, even if the user did not mention tests.

Not for {{the nearest task that looks similar}}. For that, {{the alternative}}.

Words in capitals, such as `{{a placeholder used below, such as "VERSION"}}`, stand for the names and paths of your task.

## Limits

- Ask the user before {{named action}}, because {{effect}}. Wait for the answer.
- {{The limit whose breach costs most after that}}.

## Steps

1. Run `{{command}}` in {{folder}}. Expected: {{result}}.
2. {{One action}}. Expected: {{result}}.
3. {{The action named under Limits; delete this step if there is none}}. Ask first. Expected: {{result}}. After a no, stop and report what is ready.
4. Run the check.

## If something is different

- {{Input that is missing}}: {{where to look}}. Not found: ask the user.
- `{{part of an error message}}`: {{what to do}}.
- {{Simple case}}: skip step {{number}}.
- {{Case that needs more detail}}: read `references/{{file}}`.
- The same step fails twice with the same error: stop and report the error.

## Output

```
{{The output, line by line, with placeholders in capitals}}
```

Finished when the check passed after your last edit and the output is written. If the check cannot run, write "not checked" and why.
