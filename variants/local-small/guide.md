# Writing for local models up to about 14B

Tuned for no single model. Read by local models of up to about 14B parameters, which the registry places here by the size in their name. Host: any that uses a local server. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

## How it reads

- Models of 4B or less often picked the wrong skill, and tiny models got worse with more than 10 to 20 skills [LM-16].
- Long sequences fail. Qwen 3.5 9B dropped sharply by 20 tool steps, mostly by stopping early [LM-17].
- Told to plan before acting, an 8B model wrote prose and never acted. The plan phase cost it 33 points and a 4B model 14 [LM-19].
- It can leave out the last action. Naming that action took one 8B model from 0 to 5 of 5 runs on one task [LM-20].
- A skill written for a strong model can hurt: in six of eight cases a weak model did worse with it than with none. Adding what the skill had left implicit raised the result by 4 to 19 points [F24].
- More text is not always better. In one study Qwen3-4B did best with moderate detail, Qwen3-14B with detailed skills, Gemma 3 4B and 12B with concise ones, and Qwen3-8B with no hand-written skill at all [F23].

## Docs for it

- Name the skill for each recurring task in `AGENTS.md`, under `Where to look`: "Release notes: the skill `write-release-notes`" [LM-16].
- Keep the notes under 40 lines and to about 10 list items, because they count together with the rules in `AGENTS.md`: three or four numbered limits, the steps, the check with the last action, the report (inference from [F13]).
- Write out what a stronger model does unasked: which file to look at first, which command proves the change (inference from [F24]).
- Start with the first real command, not with a plan [LM-19].
- Give exact names, paths and flags. Say to write `unknown` if a fact is missing (inference).
- Keep angle-bracket tags out of the text, and the words "reasoning effort" or "reasoning strength" with a colon, also inside a sentence. The template of an unlisted model is unknown, and known ones react to them [LM-03, LM-04].

## Skills for it

- Install 10 to 20 skills at most [LM-16], each with one job. Do not send the reader from one skill to another (inference).
- Use few steps, and put every fixed sequence into a script [LM-17].
- Let the script retry timeouts and print an error that names the fix. A rule against repeating failed calls changed nothing, and hiding the error text lowered success [LM-18].
- Show one literal example of the output (inference). Keep to one or two format constraints: for 12 of 15 models tested, large ones included, the chance to meet all of them fell below half at three or fewer [LM-21].
- Leave judgement to the user: name the cases in which the model stops and asks (inference).
- Name the last action and its right result [LM-20].
- Try the task with the skill and without it, and delete the skill if it does not help [F23].

## Host facts

- Ollama gives a window of only 4K tokens by default below 24 GiB of video memory, and recommends at least 64,000 for agents [LM-27]. Check this first: with 4K, `AGENTS.md` alone can push out the task (inference).
- A long list of tools hurts. Four older 8B models lost 33% to 82% of their tool-call accuracy as the list grew from 8K to 120K tokens [LM-24]. Turn off tool servers that the project does not use (inference).
- For local models Cline recommends its compact prompt, focused tasks, and a new task when the context gets large [LM-28].

## Not known

No study tested a model of this size on project docs in a coding agent. The results on detail come from a benchmark of household tasks [F23]. The limit of 14B is a rule of thumb.
