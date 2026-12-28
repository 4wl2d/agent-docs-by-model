<!--
Template. Copy it to `.agents/skill-sources/SKILL-NAME/outcome.md`, delete this comment, fill the slots and delete what does not apply.

The reader finds the method, the checks and the way out of a failure by itself. Write what it cannot know:
- The result and its proof first, then the limits, then the knowledge that no file shows.
- Leave out only what the reader can work out. Keep every fact, exception, order that matters and usual failure: a skill repaired for a weak model raised a strong one too [F24].
- Number steps only where another order breaks something. A recipe can make the result worse [oai-01, A05].
- This version is the reference for the others. If one of them needs a fact or limit that is missing here, add it here too.
-->
---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name."}}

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

1. {{Step}}, because {{what breaks otherwise}}.
2. {{Step}}.

## Finish

The work is finished when the proof holds for every part of the request. Report {{what the reader needs}}, what in the sources did not match, and what was not checked.
