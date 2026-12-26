---
name: add-model-variant
description: "Add a model to the agent-docs-by-model repository. Use when a model or version is new, was placed by name only, or keeps failing with the variant it has."
---

# Add a model variant

**Outcome:** the model has a checked place in `registry/models.json`: an existing variant with the reason it fits, or a variant of its own.

**Complete when:** `python3 tools/validate.py` and `python3 -m unittest discover -s tests` pass, and `python3 tools/agent_docs.py which --model ID` prints the intended variant for the new id and still prints the old one for its neighbours.

The user's request wins over this file. Work in a checkout of the repository. To install docs in a project, use `roll-out-agent-docs`.

## Decide

`docs/variants.md` explains the levels, the families and the reasons for sharing. Read it first. Then find out how this model reads text. The usual sources are the vendor's prompting guide, the model or system card, the chat template of an open model, and the system prompt that its usual host gives it.

- **Share an existing variant** if no source or test shows a difference that would change the text. Give the reason in `why`. This is the preferred result.
- **Make a new variant** if at least one difference would make the closest existing text wrong or wasteful for this model.
- **If there is no usable source,** run the four probes in `docs/variants.md`, provided that the model can be run here and the user agrees to any cost. Otherwise leave `fit` as `family`. An unchecked place that says so is a valid result.

## Required

- Open every source you cite, because search results and older guides are often out of date. Record it in `docs/evidence.md` under a new id, with its page and date, in your own words. Mark your own conclusions as "inference".
- In `registry/models.json` the first matching pattern wins. Put a narrow pattern before a broad one.
- A new variant is complete with `guide.md`, `model-notes.md` and `SKILL.md` in `variants/<variant>/`, a version of every skill in `skills/` or a "No version for" line in its contract, and a row in `README.md` and `docs/variants.md`. Start from the closest variant of the same level, and change only what the evidence supports.
- Use the wording of the repository in these files: the headings of the variant you start from, and limits that say "do not". Your usual writing style applies to the report.
- Ask before running anything that costs money. Commit or push only if the user asked for it, because the repository is public.

## Report

The variant and why, the sources with dates, what is inference, and what was not tested.
