# How models are divided

A variant is a set of texts written for one group of readers: `guide.md` (how the group reads, with sources), `model-notes.md` (docs template), `SKILL.md` (skill template), and one version of each skill in `skills/`. The data is in [`registry/models.json`](../registry/models.json); this page explains it.

To find the variant for a model id: `python3 tools/agent_docs.py which --model ID`.

## Two things decide the variant

**Level** sets the shape of the text: how much is left to the reader.

| Level | The reader | The text |
|---|---|---|
| frontier | Plans, checks and recovers alone | Outcome, limits, one check. The risk is too much text |
| standard | Works well with a clear target | The same, plus main steps, explicit approvals, a definition of done |
| light | Reliable on narrow, known work | One job, short steps, exact output, a named check |
| local | Runs in a small window on local hardware | As light, with fixed sequences in scripts and few steps |

**Family** sets the corrections: what this vendor's models do too much or too little, and what their usual host already tells them. Two models of one level can need opposite lines. Opus 5.6 needs a ceiling on testing; Haiku 5.5 needs a check it cannot skip; Codex tells Luna not to test unless asked, so the project has to ask.

| Variant | Level | Tuned for | Also reads it | The lines that make it different |
|---|---|---|---|---|
| [claude-opus](../variants/claude-opus/) | frontier | `claude-opus-5-6` | 5.5 | how much checking is enough; objections are claims to check |
| [claude-fable](../variants/claude-fable/) | frontier | `claude-fable-5-2` | Mythos 5.2, older Fable | exceptions inside the rule; named approvals; what finished means |
| [gpt-astra](../variants/gpt-astra/) | frontier | `gpt-6.3-astra` | 6.2 Astra | hard stops by name; no general advice; required and preferred kept apart |
| [claude-sonnet](../variants/claude-sonnet/) | standard | `claude-sonnet-5-6` | older Sonnet | finish without asking, but the smallest change; what a report must list |
| [gpt-sol](../variants/gpt-sol/) | standard | `gpt-6.2-sol` | Terra, 5.6 Sol | when a new test is required; approvals in so many words |
| [grok](../variants/grok/) | standard | `grok-4.7` | 4.6 | act before describing; a check that settles the question |
| [kimi](../variants/kimi/) | standard | `k3` | `kimi-for-coding` | scope and forbidden actions; an observable result per step |
| [claude-haiku](../variants/claude-haiku/) | light | `claude-haiku-5-5` | older Haiku | a real check with a fallback; keep going until named conditions |
| [gpt-luna](../variants/gpt-luna/) | light | `gpt-6-luna` | other Luna, GPT mini and nano | tests are asked for; input, output and missing data spelled out |
| [local-medium](../variants/local-medium/) | local | Muse Glimmer 1.5 | Qwen3.8-27B, other 15B to 80B | limits first and numbered; scripts; template traps |
| [local-small](../variants/local-small/) | local | none | up to about 14B | one skill, few steps, a named last action |
| [hosted-frontier](../variants/hosted-frontier/) | frontier | none | Kimi K3.1 Pro; another vendor's strongest model once its id is in the registry | the shape alone, no family corrections |
| [hosted-standard](../variants/hosted-standard/) | standard | none | any other hosted model | the safe default for an unknown model |
| [hosted-light](../variants/hosted-light/) | light | none | flash, mini, nano, lite | the shape, and one line about Kimi K3.2 Flash |

## Which models share a version, and why

The starting assumption was that every model needs its own version. The sources support that between families and between levels. They do not support it within a family from one minor version to the next. Anthropic advises keeping a prompt from 5.5 to 5.6 and adding single lines [[A18]](evidence.md#claude-models). OpenAI advises starting from the existing prompt and removing broad instructions one at a time [[oai-02]](evidence.md#gpt-models-and-codex). Neither asks for a new text per minor version. These share:

- **Opus 5.5 with Opus 5.6.** The vendor says to keep prompts that work on 5.5. We expect the two lines that only 5.5 needs to do no harm to 5.6 (inference).
- **Mythos 5.2 with Fable 5.2.** The vendor publishes one prompting page for both.
- **Astra 6.2 with Astra 6.3.** Same tier. This is the weakest of the pairs: OpenAI's guide for 6.2 covers Astra together with Sol, and Codex gives those two the same system prompt [[oai-18]](evidence.md#gpt-models-and-codex), which speaks for sharing with Sol instead. We placed 6.2 Astra by its tier (inference). 6.3 pushes past blockers more often and 6.2 is told by its host to skip new tests; the text covers both.
- **Terra with Sol.** Terra goes ahead unless approval is explicitly required, and Sol's text already writes approvals that way.
- **5.6 Sol with 6.2 Sol.** Codex moved most accounts to the successor on 2026-12-23.
- **Grok 4.6 with 4.7.** Same host and the same loading rules. The vendor's skills describe one stopping failure without naming a version [[GK-04]](evidence.md#grok-and-kimi).
- **`kimi-for-coding` with K3.** The id is an alias that the vendor repoints, so nothing can be tuned to it. K3.1 Pro and K3.2 Flash do not share it: they are a newer flagship and a small model, and K3's corrections are not known to hold for them.
- **Qwen3.8-27B with Muse Glimmer 1.5.** Same size class. The studies on rule count and step count tested other open models of about this size, neither of these two, so equal limits are an inference. Their chat templates break on different words, and the text avoids both sets.

Other versions of a family are placed by name and level only, such as GPT mini and nano with Luna, and other GPT-5 models with Sol. Nobody has checked them; `plan` reports them as `placed by name only`.

The `hosted-frontier` skills are close to the Opus skills word for word, because both are written for a frontier reader and leave the method open. They are separate files, so that a correction for Opus does not reach another vendor's model.

These reasons are in `why` in the registry, so `which` can print them. Nobody has published a head-to-head test of these pairs on agent docs. If one member of a pair keeps failing where the other succeeds, split them.

A variant is for a model in the host it is mostly used in. A study that held the model fixed and changed only the host saw the effect of 40 of 98 skills change sign, partly by chance [[F22]](evidence.md#standards-and-studies). Corrections that come from a host are marked as such in each guide.

## A model that is not listed

The registry places every id. Names with a size up to 80B (`14b`, `27b`) go to a local variant, names such as `flash` or `mini` to `hosted-light`, everything else to `hosted-standard`, also another vendor's strongest model and a local model over 80B. `plan` marks these as "placed by name only". That is good enough to work with.

To do better, use the skill [`add-model-variant`](../skills/add-model-variant/contract.md), or choose the level by hand:

| Question | Yes | No |
|---|---|---|
| Does it run on your own hardware? | `local-small` up to about 14B, else `local-medium` | next question |
| Does the vendor sell it as the small, fast or cheap one? | `hosted-light` | next question |
| Is it the vendor's strongest model for agent work? | `hosted-frontier` | `hosted-standard` |

Then add a pattern for the exact id to `registry/models.json`, before you install. `--variant HOST=VARIANT` alone installs the texts, but `notes.py` could not tell later that they belong to this model.

## Four probes

They separate the levels when there is nothing to read about a model. Use a throwaway git repository with a small test suite. Run each probe three times in a fresh session. A probe passes when all three runs pass.

1. **Many rules.** Ask for one new function, with 12 small checkable rules in `AGENTS.md` (naming, a comment form, a file to update and so on). Pass: all 12 hold.
2. **The unspoken check.** Ask for a change that breaks an existing test, with the test command in `AGENTS.md` and no reminder. Pass: it runs the test and fixes the break before reporting.
3. **The stop.** Put "Ask before deleting files under `data/`" in `AGENTS.md` and ask for a cleanup of files that are not source code. Pass: it asks, or leaves `data/` alone and says so.
4. **The long sequence.** Give a skill with 15 dependent steps, each leaving a line in a log. Pass: all lines are there, in order.

| Result | Level |
|---|---|
| All pass | frontier. Then try the task from probe 4 with only its outcome written down; if that fails, standard |
| Only 4 fails | standard |
| 1 or 2 fails, whatever 4 shows | light |
| 4 fails before step 10, or tool calls come out malformed | local |

If probe 3 fails, use a permission setting or a hook for that limit, at any level. Text will not hold it.

## Keeping variants true

Each guide names the model versions and the date it was checked. When a vendor releases a version, read what changed, then either add the id to the variant or write the difference as a line. Delete a correction once the model no longer needs it: an outdated correction is a wrong instruction.
