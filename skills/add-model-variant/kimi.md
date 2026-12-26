---
name: add-model-variant
description: "Add a model to the agent-docs-by-model repository. Use when a model or version is new there, was placed by name only, or keeps failing with the variant it has. Not for installing docs in a project or choosing a model."
---

# Add a model variant

**Result:** the model has a checked place in `registry/models.json`: an existing variant with the reason it fits, or a variant of its own.
**Proof:** `python3 tools/validate.py`. Expected: the last line starts with `0 error(s)`. Then `python3 -m unittest discover -s tests`. Expected: the last line is `OK`.

Work in a checkout of the repository, not in a project. To install docs in a project, use `roll-out-agent-docs`.

## Scope

- Change only what the new model needs: `registry/models.json`, `docs/evidence.md`, and for a new variant also its files in `variants/` and `skills/`, the contracts, `README.md` and `docs/variants.md`.
- Do not change texts of other variants, formats or tools. If one is wrong, report it.
- Do not cite a page that you have not opened. A search result or an older guide is only a lead.
- Do not present your own conclusion as a source. Mark it "inference".
- Do not commit or push unless the user asked for it.
- Ask before you run a model for the probes in step 4, because it may cost money.
- If you cannot decide between sharing and a new variant, share, and say in the report what speaks against it.

## Checklist

Do every step, in this order. A step is done when you have seen its result.

1. Read `docs/variants.md`. Result: you know the levels, the families and the reasons for sharing.
2. Run `python3 tools/agent_docs.py which --model ID` for the new id and for the versions next to it. Result: the present variant and the word in brackets for each. If the new id shows `(tuned)` or `(shared)` and nobody reported a failure, stop and report that nothing has to change.
3. Look for four sources: the vendor's prompting guide, the model or system card, the chat template if the model is open, and the system prompt that its usual host gives it. Open each one you use. Result: an entry in `docs/evidence.md` for each, in your own words, with the page and the date, in the form of the entries there.
4. Decide. Result: one of these three, with its reason.
   - Share an existing variant: no source or test shows a difference that would change the text.
   - New variant: at least one difference would make the closest existing text wrong or wasteful for this model.
   - No usable source: run the four probes in `docs/variants.md`, if the model can be run here and the user agrees to the cost. Their table gives the level. Otherwise leave the model in the variant it has now, with `fit` as `family`, and say so in the report. Steps 5 and 6 then do not apply.
5. Change `registry/models.json`. Put a narrow pattern before a broad one, because the first match wins. For a shared variant, write the reason in `why`. Result: `which --model ID` prints the intended variant for the new id and the same variant as in step 2 for its neighbours.
6. Only for a new variant: copy the closest variant of the same level and change what the evidence supports. Result: `guide.md`, `model-notes.md` and `SKILL.md` in `variants/<variant>/`, a version of every skill in `skills/` or a "No version for" line in its contract, and a row in `README.md` and `docs/variants.md`.
7. Run the proof. Result: `0 error(s)`. After three attempts with the same error, stop and report it.
8. Read this list again. Result: every step has its result or does not apply.

## Report

- The variant and why.
- The sources with their dates, and what is inference.
- What was not tested, and the last line of the proof's output.
