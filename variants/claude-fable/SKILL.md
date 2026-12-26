> Template. Copy to `.agents/skill-sources/<skill>/claude-fable.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/claude-fable/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only for a skill that the user alone may start, with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name." Delete this line for any other skill.}}

**Result:** {{what exists or is true afterwards}}.
**Proof:** `{{command}}` {{and what it shows when the result is right}}.

Not for {{the nearest task that looks similar}}; use {{the alternative}}.

## Limits

- Ask before {{named action}}, because {{effect}}.
- No approval is needed for {{routine steps of this skill, such as "building, running the checks, retrying a failed upload to staging"}}.
- {{Fact or format that has to be exact}}, except {{the case in which it does not apply; delete this part if there is none}}.

## Finished

The work is finished when the proof holds for {{everything it has to cover, such as "every package in the release"}}. Work through ordinary obstacles such as {{the likely ones here, such as "a timeout or a locked file"}}. Stop earlier only if {{the valid reason, such as "the tag already exists on the server"}}, and say what you found.

## What you need to know

- {{Knowledge the code does not show: where the inputs are, which source wins, what usually goes wrong}}.
- {{Condition}}: read `references/{{file}}`.
- If {{the prescribed tool}} fails, {{fallback}}. For {{the simple case}}, skip {{the optional part}}.

## Order that matters

{{Delete this section if any order works and no step needs approval.}}

1. {{Step}}, because {{what breaks otherwise}}.
2. {{The action named under Limits; delete this step if there is none}}: ask first, and carry it out once it is approved.
3. {{Step}}.

## Report

{{What the reader needs}}, anything in the sources that did not match, and what was not checked.
