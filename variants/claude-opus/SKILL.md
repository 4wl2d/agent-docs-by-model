> Template. Copy to `.agents/skill-sources/<skill>/claude-opus.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/claude-opus/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

**Result:** {{what exists or is true afterwards}}.
**Proof:** `{{command}}` {{and what it shows when the result is right}}.

Not for {{the nearest task that looks similar}}; use {{the alternative}}.

## Limits

- Ask before {{named action}}, because {{effect}}. Everything else in this skill needs no approval.
- {{Fact or format that has to be exact}}.

## What you need to know

- {{Knowledge the code does not show: where the inputs are, which source wins, what usually goes wrong}}.
- {{Condition}}: read `references/{{file}}`.

## Order that matters

{{Delete this section if any order works.}}

1. {{Step}}, because {{what breaks otherwise}}.
2. {{Step}}.

If {{the prescribed tool}} fails, {{fallback}}. For {{the simple case}}, skip {{the optional part}}.

## Finish

Run the proof once. Report {{what the reader needs}}, anything in the sources that did not match, and what was not checked.
