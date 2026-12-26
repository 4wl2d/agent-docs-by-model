> Template. Copy to `.agents/skill-sources/<skill>/grok.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/grok/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only for a skill that the user alone may start, with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name." Delete this line for any other skill.}}

**Result:** {{what exists or is true afterwards}}.
**Proof:** `{{command}}`. It passed if {{what you see, such as "the last line says `0 failed`"}}.

End the turn when the proof passed and the report is written. End it earlier only if every step that is left needs an answer from the user, or is blocked by an obstacle that two different attempts did not solve.

Not for {{the nearest task that looks similar}}; use {{the alternative}}.

## Limits

- Ask before {{named action}}, because {{effect}}. The request is the go-ahead for everything else in this skill.
- {{Fact or format that has to be exact}}.

## Steps

Do each step first and describe it afterwards. For {{the simple case}}, steps {{numbers}} are enough.

1. Run `{{command}}`.
   - {{Result that is expected}}: go on.
   - {{Other result}}: {{what to do}}.
2. {{Step}}. If {{condition}}, read `references/{{file}}` first.
3. {{The action that Limits names; delete this step if there is none}}. Ask first, with everything before it ready.
   - Yes: do it.
   - No: leave it out and name it in the report.
4. Run the proof.
   - Passed: write the report.
   - Failed: {{where to look for the cause}}, then run it again.

If {{the prescribed tool}} does not work, {{fallback}}.

{{Delete this line if the work fits in one session.}} Write the number of each finished step to `{{a path that git ignores}}`, and continue from there if earlier parts of the conversation have been summarised.

## Report

{{What the reader needs}}, the last line of the proof's output, and what was not checked.
