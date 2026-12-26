> Template. Copy to `.agents/skill-sources/<skill>/kimi.md`, delete this line and the empty line after it, and fill the slots. Rules: `format/kimi/guide.md`.

---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}. Not for {{a similar request that should not load this skill}}."
---

# {{Skill title}}

**Result:** {{what exists or is true afterwards}}.
**Proof:** `{{command}}`. Expected: {{what you see, such as "the last line says `0 failed`"}}.

## Scope

- Change only {{paths or things this skill may change}}.
- Do not {{an action that might seem helpful, such as "update other packages"}}. List it in the report instead.
- Ask before {{named action}}, because {{effect}}.
- If {{the most likely gap in a request, such as "no version is named"}}, {{the default, such as "use the newest tag"}}. If anything else is unclear and would change the result, stop and ask.

## Checklist

Do every step, in this order. A step is done when you have seen its result.

1. {{Action}}: `{{command}}`. Result: {{what you see}}.
2. {{Action}}. If {{condition}}, read `references/{{file}}` first. Result: {{what you see}}.
3. Run the proof. Result: the expected output.
4. Read this list again. Result: every step has its result, and {{the file or state this skill produces}} exists.

For {{the simple case}}, skip steps {{numbers}}.

## When a step fails

Fix the first error in the output, then run the step again. After three runs with the same error, {{fallback}}. If that does not work either, stop and report.

## Report

{{What the reader needs}}, the last line of the proof's output, and each skipped step with the reason.
