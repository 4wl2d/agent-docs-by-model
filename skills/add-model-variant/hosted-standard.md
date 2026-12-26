---
name: add-model-variant
description: "Add a model to the agent-docs-by-model repository. Use when a model or version is new, was placed by name only, or keeps failing with the variant it has."
---

# Add a model variant

**Result:** the model has a checked place in `registry/models.json`: an existing variant with the reason it fits, or a variant of its own.

**Finished when** all of this holds:

- `python3 tools/validate.py` ends with `0 error(s)`.
- `python3 tools/agent_docs.py which --model ID` prints the intended variant for the new id, and still prints the old one for its neighbours.
- The report is written.

Work in a checkout of the repository, not in a project. To install docs in a project, use `roll-out-agent-docs`.

The new model is the one the request or the plan names. If it happens to be you, what you believe about yourself is not a source.

## Approvals

- Ask the user before running probes that cost money, and name the model, the number of runs and the expected cost.
- Commit or push only if the user asked for it.
- Reading sources and editing files in the checkout need no approval.

## Steps

1. **Read `docs/variants.md`.** It explains the levels, the families and the reasons for sharing.
2. **Record the present state.** Run `python3 tools/agent_docs.py which --model ID` for the new id and for two or three neighbours: ids of the same vendor, or ids with a similar name. Keep the output.
3. **Look for sources** on how this model reads:
   - the vendor's prompting guide
   - the model card or system card
   - the chat template, if the model is open
   - the system prompt that its usual host gives it

   Open each source you use. A search result, or a guide for an older model, only tells you where to look.
4. **Decide** by what you found:
   - You have usable sources or tests, and none shows a difference that would change the text: share the closest variant of the same level.
   - At least one difference would make the closest text wrong or wasteful for this model: write a new variant.
   - No usable source, but the model can be run here and the user agrees to any cost: run the four probes in `docs/variants.md`. Their table gives the level. Then choose between the first two.
   - No usable source and no probes: leave the model where step 2 found it, with `fit` as `family`. Say so in the report and stop here.
5. **Record the evidence** in `docs/evidence.md`. Follow the form of the entries there: a new id in bold, made of letters, a hyphen and a number, then the kind of source, the model and the claim in your own words, then the address and the date you opened it. Mark what you concluded yourself as "inference".
6. **Edit `registry/models.json`.** A pattern is a regular expression for the id in lower case, without a provider in front. The first match in the file wins, so a narrow pattern stands before a broad one.
   - Shared: add a row to the `models` of that variant, with `fit` set to `shared` and the reason in `why`.
   - New: add a variant before the `hosted-` ones, with the same fields as its neighbours. Set `fit` to `tuned` for the model you checked.
7. **For a new variant only,** write all of these. Start from the closest variant of the same level and change only what the evidence supports:
   - `guide.md`, `model-notes.md` and `SKILL.md` in `variants/<variant>/`. Each claim about the model in the guide names its id from `docs/evidence.md`.
   - A version of every skill in `skills/`, or a "No version for" line in its `contract.md`.
   - A row in `README.md` and one in `docs/variants.md`.
8. **Check.** Run `python3 tools/validate.py`. Then repeat the commands of step 2: the new id prints the intended variant, and the neighbours print what they did before. If a neighbour changed, the new pattern is too broad or stands in the wrong place. Correct it and run both checks again. Last, run the tests, which take about ten seconds: `python3 -m unittest discover -s tests`.

## Report

- The variant you chose, and why.
- The sources, each with its page and date.
- Which statements are inference.
- What was not tested.
- The output of the checks in step 8.
