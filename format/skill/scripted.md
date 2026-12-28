<!--
Template. Copy it to `.agents/skill-sources/SKILL-NAME/scripted.md`, delete this comment, fill the slots and delete what does not apply.

The reader breaks off after some steps in a row, so the order of the work belongs in a script and not in the text [LM-17]. In addition to what the stepwise version says, write:
- A script in `scripts/` for every fixed series of commands. It checks its input and says in one line what went wrong [LM-18]. What is left for the reader is one decision or one text at a time.
- One job, at most about five steps, each spelled out in full.
- Begin with a real action, never with a phase only for planning [LM-19]. Name the last action [LM-20].
- The limit whose breach costs most comes first [LM-01]. A limit that must hold is a check in the script or a permission setting, because a written warning is no guard [LM-14].
- If the job cannot be cut down like this, write only: "This skill has no version for your model: REASON. Tell the user, and stop."
-->
---
name: {{verb-object}}
description: "{{What it does, in under 57 characters.}} Use when {{situation in which it applies}}."
---

# {{Skill title}}

{{Only with `disable-model-invocation: true` in the frontmatter: "Start this skill only when the user asks for it by name."}}

Result: {{the one thing that exists afterwards, with its path}}.

## Limits

1. {{The limit whose breach costs most, such as "Ask the user before you change a file under `exports/`, because it is the only copy"}}.
2. If {{the fact that may be missing}} is missing, write `unknown` and ask the user.

If two limits conflict, follow the one with the lower number.

## Steps

1. Run `{{bash .agents/skill-sources/SKILL-NAME/scripts/SCRIPT.sh ARGUMENT}}`. It does {{the fixed sequence}} and prints {{what to look for}}.
2. {{The one thing that needs the reader: what to write, and in which file}}. Use this form. The values are an example:

    {{literal example of a finished output, 3 to 8 lines}}

3. Last action: run `{{check command}}`.

| Step 3 prints | Do this |
|---|---|
| `{{success line}}` | report the path of the result and this line |
| `{{known error}}` | {{fix}}, then run step 3 again |
| anything else, or the third failure | stop and report the last 20 lines |
