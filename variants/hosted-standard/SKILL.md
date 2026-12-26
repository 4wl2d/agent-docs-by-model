> Template. Copy to `.agents/skill-sources/<skill>/hosted-standard.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/hosted-standard/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only for a skill that the user alone may start, with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name." Delete this line for any other skill.}}

**Result:** {{what exists or is true afterwards}}.
**Finished when:** `{{command}}` {{shows this result}}, and the report is written.

Not for {{the nearest task that looks similar}}; use {{the alternative}}. Names and paths in the request win over the ones here.

## Approvals and limits

- Ask the user before {{named action}}, because {{effect}}. Name the action, then wait for the answer.
- No approval is needed for {{the routine steps, such as "reading the inputs and writing the draft"}}.
- {{Fact or format that has to be exact}}.

## Steps

1. {{Action}}: `{{command}}`. It worked when {{observable result}}.
2. {{Action}}. It worked when {{observable result}}.
3. {{The action named under Approvals and limits; delete this step if there is none}}. Ask first and wait for the answer. It worked when {{observable result}}.
4. Check the result: `{{command}}`. If it shows {{failure}}, {{what to correct}} and run it again.

For {{the simple case}}, skip {{step or steps}}.
If {{condition}}, read `references/{{file}}` first.

## If something goes wrong

- {{The prescribed tool}} fails or is missing: {{fallback}}.
- {{A needed input}} is missing: {{ask for it, or leave the field empty and say so in the report}}.
- The same step still fails after three different attempts: stop and report the error and what you tried.

## Report

- {{What the reader needs first}}.
- The output of the check, or "not run" and the reason.
- What did not match, what you assumed, and what is open.
