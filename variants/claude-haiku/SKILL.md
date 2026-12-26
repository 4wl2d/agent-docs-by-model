> Template. Copy to `.agents/skill-sources/<skill>/claude-haiku.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/claude-haiku/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

**Result:** {{one thing that exists afterwards, with its path and format}}.
**Check:** `{{command}}`. It passes when {{what the output shows}}. {{What does not count, such as "A syntax check"}} does not count.

Not for {{the nearest task that looks similar}}. For that, {{the alternative}}.

Words in capitals, such as `{{one placeholder used below, such as "VERSION"}}`, are placeholders. The names and paths of your task go there.

## Limits

- Ask before {{named action}}, because {{effect}}.
- {{Fact or format that has to be exact}}.

## Steps

1. Search for {{what to find first}} in {{folder}}. You need {{what to take from it}}.
2. {{One action, with the exact command if there is one}}. Expected: {{result}}.
3. Run the check.

## If something goes wrong

| What you see | What to do |
|---|---|
| {{Input that is missing}} | {{where to look; if it is not there, ask the user}} |
| {{Part of an error message}} | {{what to do}} |
| {{The simple case}} | Skip step {{number}} |
| {{The case that needs more detail}} | Read `{{path, such as ".agents/skill-sources/SKILL-NAME/references/FILE.md"}}` |
| The check cannot run | {{fallback, such as "run the type checker"}} |
| The fallback cannot run either | Write "not checked" and the error message in the report |
| The same step fails twice with the same error | Stop and report the error |

## Finish

You are finished when {{the last condition, such as "every file in the list has an entry"}} and the check passed after the last change, or when the table tells you to stop or to write "not checked". A list of remaining work is not the end.

Report {{two to four things the reader needs}}, and the last line of the check.
