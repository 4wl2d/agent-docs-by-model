---
name: add-model-variant
description: "Add a model to the agent-docs-by-model repository. Use when a model or version is new, was placed by name only, or keeps failing with the variant it has."
---

# Add a model variant

**Result:** the model has a checked place in `registry/models.json`: an existing variant with the reason it fits, or a variant of its own.

**Proof:** `python3 tools/validate.py` and `python3 -m unittest discover -s tests` pass, and `python3 tools/agent_docs.py which --model ID` prints the intended variant for the new id and still prints the old one for its neighbours.

Work in a checkout of the repository, not in a project. To install docs in a project, use `roll-out-agent-docs`.

## Decide first

`docs/variants.md` explains the levels, the families and the reasons for sharing. Then find out how this model reads: the vendor's prompting guide, the model or system card, the chat template of an open model, and the system prompt that its usual host gives it. Open each source you cite; a search result or an older guide is only a lead. If the model is your own, what you believe about yourself is not a source either.

- **Share** when no source or test shows a difference that would change the text. Give the reason in `why`.
- **A new variant** needs at least one difference that would make the closest existing text wrong or wasteful for this model.
- **Without a usable source,** run the four probes in `docs/variants.md`, if the model can be run here and the user agrees to any cost. Otherwise leave `fit` as `family`.

## Limits

- Each source goes into `docs/evidence.md` under a new id, with its page and date, in your own words. The guide cites these ids. Mark what you concluded yourself as "inference".
- The first matching pattern in `registry/models.json` wins, so a narrow pattern stands before a broad one.
- A new variant is complete: `guide.md`, `model-notes.md` and `SKILL.md` in `variants/<variant>/`, a version of every skill in `skills/` or a "No version for" line in its contract, and a row in `README.md` and `docs/variants.md`. Start from the closest variant of the same level and change what the evidence supports.
- Commit or push only if the user asked for it.

## Report

The variant and why, the sources with dates, what is inference, and what was not tested.
