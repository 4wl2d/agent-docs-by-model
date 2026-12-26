> Template. Copy to `.agents/skill-sources/<skill>/local-small.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/local-small/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only for a skill that the user alone may start, with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name." Delete this line for any other skill.}}

Result: {{the one thing that exists afterwards, with its path}}.

Not for {{the nearest task that looks similar}}; use {{the alternative}}.

## Limits

1. {{The limit whose breach costs most, with its action and path, such as "Ask before you change a file under `exports/`"}}.
2. If {{the fact that may be missing}} is missing, write `unknown` and ask the user.

## Steps

Run the commands in the project folder.

1. Run `{{command that shows the input}}`.
2. {{One thing to write, and in which file}}. It has this form. The values are an example:

    {{literal example of a finished output, 3 to 5 lines}}

3. {{Only if this step needs a yes: "Ask the user before you change the files under `exports/`, and wait for the answer. After a no, stop and report."}} Run `{{python3 .agents/skill-sources/SKILL-NAME/scripts/SCRIPT.py ARGUMENT}}`.

Stop and ask the user if {{the case that needs judgement}}.

## Finish

Last action: run `{{check command}}`. It is right when it prints `{{success line}}`. If not, fix the first error and run it again. After three failures stop.

Report the path of the result, the last line of the check, and what is `unknown`.
