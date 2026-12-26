---
name: add-model-variant
description: "Add a model to the agent-docs-by-model repository. Use when a model or version is new, was placed by name only, or keeps failing with the variant it has."
---

# Add a model variant

**Outcome:** the model has a checked place in `registry/models.json`: an existing variant with the reason it fits, or a variant of its own.

**Done when:** `python3 tools/validate.py` and `python3 -m unittest discover -s tests` pass, and `python3 tools/agent_docs.py which --model ID` prints the intended variant for the new id and still prints the old one for its neighbours.

Work in a checkout of the repository. To install docs in a project, use `roll-out-agent-docs`.

## Approval

- The user's approval is required before you run a model or anything else that costs money.
- The user's approval is required before you commit or push, because the repository is public. If the request already asks for it, that is the approval.
- Everything else in this skill needs no approval.

## Steps

1. Read `docs/variants.md`. It explains the levels, the families and the reasons for sharing.
2. Run `python3 tools/agent_docs.py which --model ID` for the new id and for two neighbours. Result: the variant each one has now.
3. Collect sources: the vendor's prompting guide, the model or system card, the chat template of an open model, and the system prompt that its usual host gives it. Open each one. A search result or an older guide is only a lead. Result: each source is in `docs/evidence.md` under a new id, with its page and date, in your own words. Your own conclusions are marked "inference".
4. Decide with this table.

| What the sources and tests show | Do this |
|---|---|
| No difference that would change the text | Share the existing variant. Write the reason in `why` |
| At least one difference that makes the closest text wrong or wasteful for this model | Make a new variant |
| No usable source, and the model can be run here | Ask for approval of the cost, then run the four probes in `docs/variants.md`. Their table gives the level |
| No usable source, and the probes cannot run or are not approved | Leave `fit` as `family`, and say so in the report |

5. Edit `registry/models.json`. The first matching pattern wins, so a narrow pattern stands before a broad one.
6. For a new variant, start from the closest variant of the same level and change only what the evidence supports. Write one file at a time:
   - `guide.md`, `model-notes.md` and `SKILL.md` in `variants/<variant>/`
   - a version of every skill in `skills/`, or a "No version for" line in its contract
   - a row in `README.md` and in `docs/variants.md`
7. Run both commands from "Done when". Compare the neighbours with step 2.

Use the wording of the repository in these files: the headings of the variant you start from, short list items, and limits that say "do not". This applies even where your usual writing style differs.

If the user's request differs from this file, follow the request. If two sources disagree, prefer the newer one from the vendor or the host's own code, and record both.

## Report

The variant and why, the sources with dates, what is inference, and what was not tested.
