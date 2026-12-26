# Writing for a frontier model without a variant of its own

Tuned for no model. Read by the strongest model of a vendor that has no variant here. The registry sends Kimi K3.1 Pro here, its vendor's current flagship [KM-01]. Host: any. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

Nobody has checked the readers of this variant. It has the shape of its level and no corrections for a family.

## How it reads

Each point is documented for a Claude model and for GPT-6 Astra. That a new model shares them is an inference.

- They work best from an outcome, the limits and a way to check the result [A05]. Recipes can lower the quality [oai-01].
- Conflicting instructions cost extra thinking [A20] or make the model stop early [oai-10].
- General caution leads to requests for approval that nobody needs [A07, oai-11].
- Some end a turn with a list of what is left, an offer to continue or a first version [A08, oai-15].
- They check their work without being told [A02, oai-16]. In a toy benchmark, a line that asked for extra checking raised the cost of Opus 5.5 without a gain [A19].

## Docs for it

- Write the outcome, the limits and the check. Leave the method open unless the order is fragile.
- Name each action that needs approval once, with its effect, and say that the rest needs none.
- Say what finished means as conditions that can be observed.
- Do not borrow a correction from another variant before you have seen the behaviour. Text tuned for one model can lower the results of another, even a stronger one [F31].
- Back a limit that has to hold with a permission setting or a hook. In a small test, a cleanup next to a written "Do not delete it" went wrong in most runs of two Claude models [LM-14].

## Skills for it

- Start with the outcome and the proof. Number steps only where order matters.
- Say when the skill does not apply, what may be skipped and what to do if a tool fails. In one study the skills that made results worse lacked this [F20].
- Keep it compact. In the same study the longest skills, on five tasks, gained almost nothing [F18].
- Do not ask for its reasoning in the reply, because some models refuse that [A29]. Ask for the evidence.
- Describe the edit and not the tool for it. Hosts give different models different edit tools [H13].

## Host facts

- No host that was checked picks docs or skills by model [H01].
- K3.1 Pro is the only model with a pattern here, so `plan` picks this variant for no other. For another model, add a pattern for its exact id to `registry/models.json` in the repository, then install. Without one, `notes.py` can print another variant's notes if the project has several.
- In a host without a session lookup, such as OpenCode or Cursor, `notes.py` needs `--model ID`. Otherwise it prints the most explicit notes installed for such hosts.
- Codex, Kimi Code and, for GPT models, OpenCode start subagents by default only on request. The request can stand in the docs or in a skill [oai-26, KM-15, H23].
- Gemini CLI does not read `AGENTS.md` unless its settings name it [H27].
- A skill that helps in one host can hurt in another with the same model. A study saw this for 40 of 98 skills, partly by chance [F22].

## Not known

Everything that sets this one model apart. That holds for K3.1 Pro too: K3's corrections in `kimi` are not known to apply to it. The notes hold a short general line for most of the cases below. If the model does one of these things in the first sessions, make that line exact, and add only what is needed:

| It does this | What the line has to say |
|---|---|
| Repeats checks that passed | How much checking is enough |
| Reports work that no check covers | The command, its pass result, what to do if it cannot run |
| Changes things nobody asked for | The scope, and "list the rest in the report" |
| Stops with a plan or an offer | That this stop is not the end, by name |
| Goes past an approval | Nothing. Use a permission setting or a hook |

To find out more, run the four probes in `docs/variants.md` with this model, then use the skill `add-model-variant`. Both are in `https://github.com/4wl2d/agent-docs-by-model`.
