---
name: add-model-variant
description: "Add a model to the agent-docs-by-model repository. Use when a model or version is new, was placed by name only, or keeps failing with the variant it has."
---

# Add a model variant

**Result:** the model has a checked place in `registry/models.json`: an existing variant with the reason it fits, or a variant of its own.

**Done when:** `python3 tools/validate.py` and `python3 -m unittest discover -s tests` pass, and `python3 tools/agent_docs.py which --model ID` prints the intended variant for the new id and still prints the old one for its neighbours. Then the report is written.

Work in a checkout of the repository, not in a project. To install docs in a project, use `roll-out-agent-docs`.

## Limits

- Ask before running a probe that costs money. Commit or push only if the user asked for it.
- Open every source you cite. A search result or an older guide is only a lead.
- Write down as a fact only what a source says. Mark what you concluded yourself as "inference".
- If the model shares a variant, you may add a single line that it needs and that does the other readers no harm. Leave the texts of all other variants as they are, and suggest changes in the report.

If another detail is unclear, choose the most sensible option, go on, and name the choice in the report.

## Steps

1. Read `docs/variants.md`. It explains the levels, the families and the reasons for sharing. Run `python3 tools/agent_docs.py which --model ID` for the new id and for its neighbours, such as the version before it, and keep the output for the comparison at the end.
2. Find out how the model reads. Look for the vendor's prompting guide, the model or system card, the chat template of an open model, and the system prompt that its usual host gives it. Stop searching when each of these is read or known to be missing.
3. Add each source to `docs/evidence.md` as you read it, under a new id, with its page and date, in your own words. A guide cites these ids.
4. Decide:

| What you found | Do this |
|---|---|
| There are sources or tests, and none shows a difference that would change the text | Share the existing variant. Write the reason in `why` |
| At least one difference makes the closest existing text wrong or wasteful for this model | Make a new variant, as in step 6 |
| No usable source, the model can be run here, and the user agrees to any cost | Run the four probes in `docs/variants.md`, then decide by their table |
| No usable source, and the probes cannot be run or the user does not agree to the cost | Leave `fit` as `family` |

5. Edit `registry/models.json`. The first matching pattern wins, so a narrow pattern stands before a broad one.
6. For a new variant, start from the closest one of the same level and change what the evidence supports. It is complete with all of these:
   - `guide.md`, `model-notes.md` and `SKILL.md` in `variants/<variant>/`;
   - a version of every skill in `skills/`, or a "No version for" line in its contract;
   - a row in `README.md` and in `docs/variants.md`.
7. Run the checks from "Done when". Fix the errors and run them again. Compare the neighbours with step 1.

## Report

- The variant chosen and why.
- The sources, with dates.
- What is inference, what you assumed, and what was not tested.
- Every file changed.
