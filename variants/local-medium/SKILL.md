> Template. Copy to `.agents/skill-sources/<skill>/local-medium.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/local-medium/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only for a skill that the user alone may start, with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name." Delete this line for any other skill.}}

Result: {{the one thing that exists afterwards, with its path}}.

Not for {{the nearest task that looks similar}}; use {{the alternative}}.

## Limits

1. {{The limit whose breach costs most, with its action and path, such as "Ask before you change a file under `exports/`, because it is the only copy"}}.
2. {{Fact or format that has to be exact}}.
3. If {{the input or fact that may be missing}} is missing, write `unknown` and ask the user.

If two limits conflict, follow the one with the lower number.

## Steps

Run the commands in the project folder.

1. Run `{{command that shows the input}}`. It prints {{what to look for}}.
2. {{The step that needs judgement: what to write, and in which file}}. Use the form under Output.
3. {{Only if this step needs a yes: "Ask the user before you change the files under `exports/`, and wait for the answer. After a no, stop and report."}} Run `{{python3 .agents/skill-sources/SKILL-NAME/scripts/SCRIPT.py ARGUMENT}}`. It does {{the fixed sequence}}.

| Step 3 prints | Do this |
|---|---|
| `{{success line}}` | go to Finish |
| `{{known error}}` | {{fix}}, then run step 3 again |
| anything else | stop and report the last 20 lines |

{{Delete this line if every step is needed.}} For {{the simple case}}, skip step {{number}}.

{{Delete this line if there is no reference file.}} If {{the case that needs more detail}}, read `{{path from the project root: .agents/skill-sources/SKILL-NAME/references/FILE.md}}`.

If you are not sure about a flag, run the command with `--help`.

## Output

`{{path of the output file}}` has this form. The values are an example:

    {{literal example of a finished output, 3 to 8 lines}}

## Finish

Last action: run `{{check command}}`. It is right when it prints `{{success line}}`. If not, fix the step that it names and run it again, at most three times, then stop.

Report the path of the result, the last line of the check, and what is `unknown` or was not checked.
