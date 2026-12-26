> Template. Copy to `.agents/skill-sources/<skill>/gpt-astra.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/gpt-astra/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only for a skill that the user alone may start, with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name." Delete this line for any other skill.}}

**Outcome:** {{what exists or is true afterwards}}.
**Complete when:** `{{command}}` {{and what it shows when the result is right}}.

The user's request wins over this file. {{The nearest task that looks similar}} is a different job; use {{the alternative}}.

## Required

- {{Fact, format or limit that has to be exact}}, because {{what breaks otherwise}}.
- A denied permission, a blocking hook or a policy message ends the step, unless the user approves going on. Ordinary failures, such as a timeout, may be worked around within the task.
- Stop as well at {{named failure}}, because {{reason}}, and report {{what the user needs to decide}}.

## Preferred

{{Delete this section if there is nothing to prefer.}}

- {{Tool, script or pattern that usually works}}. If it fails, {{fallback}}. For {{the simple case}}, skip {{the optional part}}.

## Where to look

{{Delete this section if there are no reference files.}}

- {{Condition}}: `references/{{file}}`.

## Order that matters

{{Delete this section if any order works and no step needs approval.}}

1. {{Step}}, because {{what breaks otherwise}}.
2. {{Step}}.
3. {{Named action that needs approval}}. Ask before this step, because {{effect}}. Prepare everything else first, so that only this step is left.

## Delegation

{{Delete this section if the work is one piece.}}

Use subagents for {{independent parts}}. Each gets its own files and returns {{what the main thread needs}}.

## Report

{{What the reader needs, such as "the tag and the entries without an issue number"}}, and what was not checked.
