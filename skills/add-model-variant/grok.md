---
name: add-model-variant
description: "Add a model to the agent-docs-by-model repository. Use when a model or version is new, was placed by name only, or keeps failing with the variant it has."
---

# Add a model variant

**Result:** the model has a checked place in `registry/models.json`: an existing variant with the reason it fits, or a variant of its own.
**Proof:** `python3 tools/validate.py` ends with `0 error(s)`, `python3 -m unittest discover -s tests` ends with `OK`, and `python3 tools/agent_docs.py which --model ID` prints the intended variant for the new id and still prints the old one for its neighbours.

End the turn when the proof holds and the report is written, or when only a question to the user is left. If two different fixes for the same error fail, finish the rest and end with the error in the report.

Work in a checkout of the repository, not in a project. To install docs in a project, use `roll-out-agent-docs`.

## Limits

- Cite only sources that you opened. A search result or an older guide is a lead, not a source.
- Mark what you concluded yourself as "inference".
- Ask before running the probes in step 4 if they cost money or quota.
- Commit or push only if the user asked for it.

## Steps

Do each step first and describe it afterwards.

1. Run `python3 tools/agent_docs.py which --model ID` for the new id and for the versions next to it, and keep the output.
   - The new id shows `(family)`: it was placed by name, go on.
   - It shows `(tuned)` or `(shared)`: go on only if the model fails with this variant, and write down where it fails. Otherwise report that nothing has to change.
2. Read `docs/variants.md`, then the guide of the variant from step 1.
3. Open what exists of these: the vendor's prompting guide, the model or system card, the chat template if the model is open, and the system prompt that its usual host gives it. Write what each says about this model as a reader into `docs/evidence.md`, in your own words, with the page and the date. Follow the form of the entries there.
4. Decide by what you found:
   - Nothing that would change the text: share the existing variant.
   - A difference that would make the closest existing text wrong or wasteful for this model: write a new variant.
   - No usable source: run the four probes in `docs/variants.md`, if the model can be run here and the user agrees to any cost. Their table gives the level. Otherwise leave the model in the variant it has now, with `fit` as `family`, skip steps 5 and 6, and say so in the report.
5. Change `registry/models.json`. The first matching pattern wins, so a narrow pattern stands before a broad one. For a shared variant, write the reason in `why`.
6. Only for a new variant: start from the closest variant of the same level and change what the evidence supports. It is complete when it has all of these:
   - `guide.md`, `model-notes.md` and `SKILL.md` in `variants/<variant>/`
   - a version of every skill in `skills/`, or a "No version for" line in its contract
   - a row in `README.md` and in `docs/variants.md`
7. Run the proof.
   - An error: fix the file it names and run it again.
   - A neighbour changed its variant: the new pattern is too broad or stands too early. Correct it and repeat.

## Report

The variant and why, the sources with dates, what is inference, what was not tested, and the output of the proof.
