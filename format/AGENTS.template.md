> Template. Replace every slot in double braces and delete the sections that would be empty. `Commands` and `Done` stay. Rules: `format/docs.md`.

# {{Project name}}

{{One sentence: what this is and for whom. Add the stack only if there is no README.}}

## Ask first

- {{Named action that needs the user's go-ahead}}; {{what it would affect}}.

## Commands

- {{Check one module or file}}: `{{exact command}}`
- {{Full check before finishing}}: `{{exact command}}` ({{duration or requirement, if it matters}})

## Rules

- {{Convention the code does not show, with its scope}}, because {{reason}}.

## Traps

- {{Fact that would surprise someone new to the code}}.

## Where to look

- {{Condition, such as "Changing the schema"}}: `{{path}}`
- {{Condition, such as "Tagging a version"}}: skill `{{name of a project skill}}`

## Done

- {{Observable condition, such as "the module check passes for every changed module"}}.
- The report says what changed, which commands ran with their result, and what was not checked.
