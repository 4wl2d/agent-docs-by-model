> Template. Copy to `.agents/skill-sources/<skill>/claude-sonnet.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/claude-sonnet/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only for a skill that the user alone may start, with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name." Delete this line for any other skill.}}

**Result:** {{what exists or is true afterwards}}.
**Done when:** `{{command}}` {{and what it shows when the result is right}}, and the report is written.

Not for {{the nearest task that looks similar}}; use {{the alternative}}.

## Limits

These hold until the report is written.

- Ask before {{named action}}, because {{effect}}.
- Change only {{files or systems this skill covers}}. Suggest anything else in the report.
- {{Fact or format that has to be exact}}.

If another detail is unclear, choose the most sensible option, go on, and name the choice in the report.

## Steps

1. {{Read or collect the input}}: `{{path or command}}`. {{What you have afterwards}}.
2. {{Main step}}, because {{what breaks in another order; delete this part if nothing does}}.
3. {{Main step}}. For {{the simple case}}, skip it.
4. {{The action named under Limits; delete this step if there is none}}. Ask first and wait for the answer.
5. Run `{{command from "Done when"}}`. If it fails, {{what to do}}.

{{Condition}}: read `references/{{file}}`.

## If something goes wrong

- {{The prescribed tool}} fails: {{fallback}}.
- {{An input}} is missing: {{what to do, and what to write in the report}}.

## Report

- {{What was made or changed, with full paths}}.
- The result of the check, and anything that failed.
- What you assumed, and what you did not read or test.
{{Add a fixed output format only if a person or a tool depends on it, and say which text it covers.}}
