# Contract: add-model-variant

**Outcome.** A model that this repository did not cover, or placed only by name, has a checked place in `registry/models.json`: an existing variant with the reason it fits, or a variant of its own. `python3 tools/validate.py` passes.

**Use when** a new model or a new version appears, `plan` says "placed by name only", or a model keeps failing with the variant it has.

**Not when** the goal is to install docs in a project (`roll-out-agent-docs`).

No version for `claude-haiku`: judging how another model reads takes long, open-ended research; use a stronger model.
No version for `gpt-luna`: judging how another model reads takes long, open-ended research; use a stronger model.
No version for `local-medium`: judging how another model reads takes long, open-ended research; use a stronger model.
No version for `local-small`: judging how another model reads takes long, open-ended research; use a stronger model.
No version for `hosted-light`: judging how another model reads takes long, open-ended research; use a stronger model.

## Must hold

1. **Work in a checkout of this repository**, not in a project. Read `docs/variants.md` first.
2. **Evidence before text.** Look for the vendor's prompting guide, the model card or system card, the chat template of an open model, and the host's own system prompt for the model. Open every source you cite. Record the page and the date in `docs/evidence.md`. What you conclude yourself is marked "inference".
3. **Share if you can.** Use an existing variant when no source or test shows a difference that would change the text. Write the reason in `why`. A new variant needs at least one difference that would make the closest existing text wrong or wasteful for this model.
4. **If there is no usable source**, run the four probes in `docs/variants.md` with the model, if it can be run here and the user agrees to any cost. Otherwise leave `fit` as `family`.
5. **A new variant is complete**: `guide.md`, `model-notes.md` and `SKILL.md` in `variants/<variant>/`, and a version of every skill in `skills/`, or a "No version for" line in its contract, and a row in `README.md` and `docs/variants.md`. Start from the closest variant of the same level.
6. **Pattern order matters** in `registry/models.json`: the first match wins, so a narrow pattern stands before a broad one.
7. **Commit or push only if the user asked.**

## Check

`python3 tools/validate.py` and `python3 -m unittest discover -s tests` pass, and `python3 tools/agent_docs.py which --model ID` prints the intended variant for the new id and still prints the old variant for its neighbours.

## Report

The variant chosen and why, the sources with dates, what is inference, what was not tested.

## Tried with

See "Tried here" in `docs/evidence.md` of the repository. Versions not named there are untested.

## Required text

- contains: `registry/models.json`
- contains: `docs/variants.md`
- contains: `docs/evidence.md`
- contains: `python3 tools/validate.py`
- contains: `which --model`
