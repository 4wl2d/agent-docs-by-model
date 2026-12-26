> Template. Copy to `.agents/skill-sources/<skill>/hosted-frontier.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/hosted-frontier/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only for a skill that the user alone may start, with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name." Delete this line for any other skill.}}

**Result:** {{what exists or is true afterwards}}.
**Proof:** `{{command}}` {{and what it shows when the result is right}}.

Not for {{the nearest task that looks similar}}; use {{the alternative}}. Paths and names in the request win over the ones here.

## Limits

- Ask before {{named action}}, because {{effect}}. Everything else in this skill needs no approval.
- {{Fact or format that has to be exact}}.

## What you need to know

- {{Knowledge the code does not show: where the inputs are, which source wins, what usually goes wrong}}.
- {{Condition}}: read `references/{{file}}`.
- For {{the simple case}}, skip {{the optional part}}. If {{the prescribed tool}} fails, {{fallback}}.

## Order that matters

{{Delete this section if any order works and no step needs approval.}}

1. {{Step}}, because {{what breaks otherwise}}.
2. {{Step that Limits names; delete it if there is none}}: ask first, with everything before it ready.
3. {{Step}}.

## Finish

Run the proof once. Report {{what the reader needs}}, what in the sources did not match, and what was not checked.
