# Writing for a hosted model nobody has checked

Tuned for no model. Read by every hosted model that matches no other variant, and by a model that `which` cannot identify. Host: any. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

This is the safe default. It has the shape of its level and no corrections for a family.

## How it reads

Observed in covered models. Expecting the same from an unknown one is an inference. If it is wrong, the cost is a few needless lines.

- Some change things nobody asked for or decide for the user [A15, KM-02]. Some go ahead unless a text requires approval in so many words [oai-14].
- Some skip a required step in part of the runs. This was seen in business tasks and not measured for coding [KM-03]. In tests with long procedures, checks were skipped or their result ignored, and the report claimed success [ALL-01].
- Some announce the next action and end the turn without it [GK-04].
- They leave out rules as the number grows [F15]. On five models, the share of answers that met every rule was 0.59 to 0.94 at 10 rules and 0.09 to 0.31 at 40 [F13].

## Docs for it

- Put approvals in one list. Each names the action and its effect. Say what needs none.
- Give the main steps, each with a result that can be observed. Leave the details of a step open.
- For each check, give the command, the result that counts as a pass, and what to do if it fails or cannot run.
- Say when a new test is required. A host may tell its model to skip tests unless the project asks for them [oai-16].
- Write rules as list items. No format won for every model, but Gemini 3.5 Flash did worse when many rules stood in prose or tables [F14].
- Do not rely on the model knowing its own id. Of five hosts whose prompts were read, only Claude Code states the exact id, and Grok Build may state a name [H31]. Do not rely on a feature that only some hosts have either. Write "if this host has subagents".
- Back a limit that has to hold with a permission setting or a hook. In a small test, a cleanup next to a written "Do not delete it" went wrong in most runs of two Claude models [LM-14].

## Skills for it

- Result, finish condition, approvals, steps, failures, report, in this order.
- Say when it does not apply and which steps may be skipped [F20].
- Repeat an approval that matters in the skill itself. Some hosts load `AGENTS.md` only in a trusted folder [oai-07, H21].
- Say that names and paths in the request win. In one study an agent used the path from a sample instead of the one in the task [F21].
- Put nothing needed only in the frontmatter, because many hosts remove it [F05]. Let the skill's name state the task, because Codex shows only names [F01].

## Host facts

- No host that was checked picks docs or skills by model [H01].
- In a host without a session lookup, such as OpenCode or Cursor, `notes.py` prints the most explicit notes installed for such hosts unless it gets `--model ID`.
- Kent and Codex do not load an `AGENTS.md` below the folder where they start [H14, oai-05]. Gemini CLI reads none unless its settings name it [H27].
- Hosts cut long files in different places [H08, oai-06]. Keep to the limits in `format/docs.md`.

## Not known

Whether this level fits the model. In the first sessions, look at three things:

- It asks about steps the notes already allow, or repeats checks that passed: try `hosted-frontier`.
- It drops rules from a short list, or reports without running the check: use `hosted-light`.
- It goes past an approval: use a permission setting or a hook, at any level.

To find out more, run the four probes in `docs/variants.md` with this model, then use the skill `add-model-variant`. Both are in `https://github.com/4wl2d/agent-docs-by-model`.
