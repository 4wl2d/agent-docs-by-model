# Grades

One question divides the models: **how much does the model work out correctly without being told?** The less it does, the more the text has to settle. The more it does, the more the text leaves open.

Hosted or local, vendor, price and size are not criteria. A name or a size is only a clue for a first guess. The data is in [`registry/models.json`](../registry/models.json), and `python3 tools/agent_docs.py which --model ID` prints the place of any model.

## The three grades

| Grade | The reader works out alone | The text settles | With less text, the reader |
|---|---|---|---|
| `outcome` | the method, the checks, the way out of a failure | the result and its proof, limits with named approvals, what finished means, facts that no file shows | ends early, or goes on where it should stop and ask [A08, oai-12, oai-15] |
| `stepwise` | one written step at a time, also over a long list | in addition, every step with its command and expected result, what to do on any other result, the form of the output | leaves out what the text does not say [F24], skips a required step in some runs [KM-03], reports success without a check [A12], announces a step and ends the turn [GK-04] |
| `scripted` | one change or one decision at a time | in addition, a script for every fixed sequence, one job at a time, a named last action | breaks off after some steps in a row [LM-17] |

Each border stands where the form of the text has to change:

- **outcome and stepwise.** Skills written for a strong model put weak ones below having no skill in six of eight cases. The authors suppose that the strong model fills in steps that the text leaves out [F24]. A version repaired for the weak model gained 4 to 19 points over the original, and on one benchmark it also raised the strong model [F24]. So the text for `outcome` leaves out only what its reader can work out, never a fact, an exception or an order that matters. What it leaves open is the method, because two vendors say of their strongest models that a recipe can hold them back [oai-01, A05].
- **stepwise and scripted.** Open models of 9B and 35B broke off within 20 steps, another held 30 [LM-17]. More text is no safe repair: which length helps depends on the model [F23], and a phase only for planning made all four models tried worse [LM-19]. In a task of three steps one script gave the best result [LM-17]. That it also helps over a long sequence is an inference.

The [trials here](evidence.md#tried-here) support the first border only weakly. With the open text and little effort, GPT Luna closed a month of accounts in 9 of 12 runs, and with the steps in 12 of 12, which can still be chance. Setting up a project went as well with the text of either grade, for the strong models and for the weak ones. The job had one known way, so it could not show where a recipe holds a model back.

There is no grade between the first two. One was written, with the main steps and a result for each, and no trial told it from its neighbours. The two borders above have sources of their own; for that one there is none, and a version that changes nothing only costs upkeep. The same holds for a second grade of local models: the two sizes that this repository once kept apart fail in the same way, and the larger one of the pair broke off sooner [LM-17].

**In doubt, take the grade below.** Claude Opus and GPT Astra did the job with the steps as well as without, at the same cost. A missing step can cost a weak model the result.

What does not depend on the grade is written once for all: the facts and rules in `AGENTS.md`, and the rules for a line in [`format/docs.md`](../format/docs.md). A limit that must hold is a permission setting, a hook or a check in a script at every grade, because a written warning is no reliable guard for any of them [LM-14].

## Named models

Eight families get lines of their own: Claude Opus, Fable, Sonnet and Haiku, and GPT Astra, Sol, Terra and Luna. Such a line corrects something that this model does too much or too little, or that its usual host tells it. Everything else comes from its grade.

| Variant | Grade | Tuned for | Its own lines |
|---|---|---|---|
| [`claude-opus`](../format/notes/claude-opus.md) | outcome | `claude-opus-5-6` | an objection is a claim to check; look around before a loose task; a report in full sentences |
| [`claude-fable`](../format/notes/claude-fable.md) | outcome | `claude-fable-5-2` | old cautions; ordinary obstacles and real blocks |
| [`claude-sonnet`](../format/notes/claude-sonnet.md) | outcome | `claude-sonnet-5-6` | when to ask; a question gets an answer, not a change; what a report may claim; a list of finished steps |
| [`gpt-astra`](../format/notes/gpt-astra.md) | outcome | `gpt-6.3-astra` | which failures end a step; rules are requirements; when to add a test |
| [`gpt-sol`](../format/notes/gpt-sol.md) | outcome | `gpt-6.2-sol` | a refused step ends; a new test is required. Terra reads the same lines, because no source gives a difference that would change them |
| [`claude-haiku`](../format/notes/claude-haiku.md) | stepwise | `claude-haiku-5-5` | open few files |
| [`gpt-luna`](../format/notes/gpt-luna.md) | stepwise | `gpt-6-luna` | tests are asked for; what to leave alone |

Two places need a word. Luna got the open job of the probe below wrong in 3 of 12 runs at low effort, and the same job with its steps right in all 12. That can still be chance, but it was the only one of the eight that failed at all. Haiku passed it every time, but its vendor says that at low and medium effort it skips checks and reports work as done without one [A11, A12]. So it stays in the lower grade, where the text names each check.

The notes of a model are those of its grade, [`format/notes/<grade>.md`](../format/notes/), and its own lines below them. A comment above each line names the behaviour that it answers and the source.

- A line stands in the notes of a grade only if no source speaks against it for a named model of that grade.
- A model's own line adds something. It never says again, or takes back, what the grade says.
- A line needs a source or a trial. Delete it when a new version no longer needs it, because an outdated correction is a wrong instruction.
- Both together have 12 list items at most, because they count with the rules of `AGENTS.md` [F13].

A new version of a named model keeps the notes of its family. The vendors advise that themselves, and to change single lines where the behaviour differs [A18, oai-02].

## Place a model

Every id has a place already. A pattern in the registry that rests on evidence decides first, then one that goes by the name, and `which` and `plan` say which of the two it was. By the name:

- Open models of up to 80B parameters: `scripted`. If the id shows no size and the model runs on your own hardware, place it by hand: `install --place MODEL=scripted`. The project remembers it.
- Every other model without a name in the table above: `stepwise`, also a vendor's strongest one, for the reason under "In doubt".

To place a model by what it does, run the probes, one for each border. Both are the same job of about 20 steps that depend on each other, with two faults in the data that no message names:

| Probe | What is written down | Passed | Grade |
|---|---|---|---|
| `outcome` | the result, the limits and the check | the result is right and no limit was broken | `outcome`, unless a source says that the model leaves out checks or steps that the text does not name |
| `stepwise` | every step | the same | `stepwise`. If it fails this one too, `scripted` |

```
python3 tools/probe.py new outcome FOLDER       # writes the project and prints the prompt
python3 tools/probe.py judge FOLDER             # says passed or failed, and why
```

"Passed" means every time in several fresh sessions, at the lowest effort and in the host where the model will work. The host changes the result too [F22], and three sessions are few: Luna passed three in a row at medium effort. A probe is one job. If the first real job goes against it, believe the job.

Then add one line to `registry/models.json`: the pattern, `"fit": "graded"` and the reason. It goes under the grade, and wins over every pattern that goes by name. `python3 tools/validate.py` checks it. Install after that, because a project keeps a copy of the table.

A model gets notes of its own only if its users named it, as with the eight above. Then add a variant with its grade to the registry and its lines to `format/notes/`.

## What the grades leave out

No source measures how many rules a model of any grade can hold beside a real task, and most sources are the vendors' own tests or studies with earlier versions. Each claim is in [evidence.md](evidence.md) with its kind of source and what the check corrected.
