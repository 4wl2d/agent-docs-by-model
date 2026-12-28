# Agent docs by model

How to write project documentation and skills for AI coding agents, graded by how much the reading model works out by itself, and skills that let an agent install them in your projects.

The readers are agents, and they differ in what a text has to settle. A strong model needs the goal, the limits and the proof, and finds the way itself. A weaker one leaves out what the text does not say. So the facts of a project are written once, for everyone, and the instructions on how to work are written per grade of model.

## Roll it out

Give an agent this repository and a prompt, for example:

> Use https://github.com/4wl2d/agent-docs-by-model. Look at the recent threads from all models, see which models were used, and install the right skills and docs for them in this project.

"This project" can also be named projects or all projects. The agent starts at [AGENTS.md](AGENTS.md), finds the version for its own grade, and does the rest. It does not commit anything, so you can read the diff first. If an earlier version of this format is installed, the same prompt brings it up to date.

Codex keeps `.agents/` read-only in its default sandbox and has no network there. Approve those steps when it asks, or start it as described in [docs/hosts.md](docs/hosts.md).

To have the skills at hand in every project without naming the repository:

```bash
python3 tools/agent_docs.py install --user
```

Needs Python 3.9 or later and git, no packages. Tested on macOS and Linux.

## The grades

| Grade | Its text gives | Models |
|---|---|---|
| `outcome` | the result and its proof, the limits, what finished means | Claude Opus, Fable, Mythos, Sonnet; GPT Astra, Sol, Terra |
| `stepwise` | in addition, every step with its command, and what to do on any other result | Claude Haiku; GPT Luna; Kimi, Grok, and every model that nothing else places |
| `scripted` | in addition, a script for every fixed sequence, one job at a time | open models of up to 80B parameters |

Claude Opus, Fable, Sonnet and Haiku, and GPT Astra, Sol, Terra and Luna also get a few lines of their own. Every other model gets the text of its grade and nothing tuned to it.

[docs/grades.md](docs/grades.md) says why each grade exists and how to place a new model. For any model id: `python3 tools/agent_docs.py which --model ID`.

## What is where

| Folder | Content |
|---|---|
| [format/](format/) | The format of [docs](format/docs.md) with the [AGENTS.md template](format/AGENTS.template.md), and that of [skills](format/skills.md) with a [template for each grade](format/skill/) |
| [format/notes/](format/notes/) | How each grade and each named model works best, one file each |
| [skills/](skills/) | The three skills, a version per grade |
| [registry/models.json](registry/models.json) | Model ids and their place |
| [docs/](docs/) | [grades](docs/grades.md), [hosts](docs/hosts.md), [evidence](docs/evidence.md) |
| [examples/](examples/) | One small project written out in full |
| [tools/](tools/) | The command-line tool behind the skills, and the probes for a new model |

## The skills

| Skill | What it does |
|---|---|
| [roll-out-agent-docs](skills/roll-out-agent-docs/) | Finds the models used in recent threads and installs docs and skills for them in one, several or all projects |
| [write-agent-docs](skills/write-agent-docs/) | Writes or updates a project's agent docs. Installed in each project |
| [write-agent-skill](skills/write-agent-skill/) | Writes a skill, or converts one, with a version per grade. Installed in each project |

## What a project gets

```
AGENTS.md                      facts and rules for every model
CLAUDE.md                      imports AGENTS.md and the Claude notes
.agents/
  agent-docs.json              which models, which hosts, which files are generated
  models/<variant>.md          how each model works best; the same in every project
  skill-sources/<skill>/       the skills, one version per grade
  format/, tools/              the rules and scripts to keep all this up to date
.claude/skills/, .agents/skills/, .kent/skills/     generated from skill-sources
.grok/rules/model-notes.md, .kimi-code/AGENTS.md    generated from models/, only for Grok and Kimi
```

Only `AGENTS.md` and the project's own skills are written by hand. Commit all of it: the generated folders are what the hosts read. If `.gitignore` covers one of them, `check` says so. `python3 tools/agent_docs.py uninstall --project PATH` removes what the installer wrote and leaves what was edited.

## Privacy

The scan reads the model, the folder and the time of a session from the stores listed in [docs/hosts.md](docs/hosts.md). It opens them read-only, returns no conversation text, and sends nothing anywhere.

## Limits

- The rules come from vendor documentation, host source code and published studies, all listed in [docs/evidence.md](docs/evidence.md). Studies of context files in general found better adherence to conventions, not more solved tasks, and disagree on cost.
- What was tried with which model is recorded in [docs/evidence.md](docs/evidence.md#tried-here).

## License

[MIT](LICENSE)
