# Agent docs by model

How to write project documentation and skills for AI coding agents, with a version for each kind of model that reads them, and skills that let an agent install them in your projects.

The readers are agents. Models differ in what they need from a text: one has to be told how much testing is enough, another has to be told to test at all. So the facts of a project are written once, for everyone, and the instructions on how to work are written per model.

## Roll it out

Give an agent this repository and a prompt, for example:

> Use https://github.com/4wl2d/agent-docs-by-model. Look at the recent threads from all models, see which models were used, and install the right skills and docs for them in this project.

"This project" can also be named projects or all projects. The agent starts at [AGENTS.md](AGENTS.md), finds the version written for its own model, and does the rest. It does not commit anything, so you can read the diff first.

Codex keeps `.agents/` read-only in its default sandbox and has no network there. Approve those steps when it asks, or start it as described in [docs/hosts.md](docs/hosts.md).

If GPT Luna does the rollout, add "and run the tests" to the prompt. Codex tells it to test only when the user asks, and in two of five trials without this addition it left the tests out.

To have the skills at hand in every project without naming the repository:

```bash
python3 tools/agent_docs.py install --user
```

Needs Python 3.9 or later and git, no packages. Tested on macOS and Linux.

## Find the right variant

| Model | Variant |
|---|---|
| Claude Opus 5.6, 5.5 | [claude-opus](variants/claude-opus/) |
| Claude Fable 5.2, Mythos 5.2 | [claude-fable](variants/claude-fable/) |
| Claude Sonnet 5.6 | [claude-sonnet](variants/claude-sonnet/) |
| Claude Haiku 5.5 | [claude-haiku](variants/claude-haiku/) |
| GPT-6.3 Astra, 6.2 Astra | [gpt-astra](variants/gpt-astra/) |
| GPT-6.2 Sol, 6.1 Terra | [gpt-sol](variants/gpt-sol/) |
| GPT-6 Luna | [gpt-luna](variants/gpt-luna/) |
| Grok 4.7, 4.6 | [grok](variants/grok/) |
| Kimi K3, `kimi-for-coding` | [kimi](variants/kimi/) |
| Muse Glimmer 1.5, Qwen3.8-27B, other local models of 15B to 80B | [local-medium](variants/local-medium/) |
| Local models up to about 14B | [local-small](variants/local-small/) |
| Kimi K3.1 Pro, and another vendor's strongest model once you add its id to the registry | [hosted-frontier](variants/hosted-frontier/) |
| Another vendor's small or fast model | [hosted-light](variants/hosted-light/) |
| Anything else | [hosted-standard](variants/hosted-standard/) |

For any model id: `python3 tools/agent_docs.py which --model ID`. Why models are grouped this way, which ones share a version and how to place a new one: [docs/variants.md](docs/variants.md).

Each variant folder holds three files:

- `guide.md`: how the model reads, what to write for it, with sources
- `model-notes.md`: the template for its project notes
- `SKILL.md`: the template for a skill

## What is where

| Folder | Content |
|---|---|
| [format/](format/) | The formats that hold for every model: [docs](format/docs.md), [skills](format/skills.md) and the [AGENTS.md template](format/AGENTS.template.md) |
| [variants/](variants/) | One folder per variant |
| [skills/](skills/) | The skills: a contract each, and a version per variant |
| [registry/models.json](registry/models.json) | Model ids and their variant |
| [docs/](docs/) | [variants](docs/variants.md), [hosts](docs/hosts.md), [evidence](docs/evidence.md) |
| [examples/](examples/) | One small project written out in full |
| [tools/](tools/) | The command-line tool behind the skills |

## The skills

| Skill | What it does |
|---|---|
| [roll-out-agent-docs](skills/roll-out-agent-docs/contract.md) | Finds the models used in recent threads and installs docs and skills for them in one, several or all projects |
| [write-agent-docs](skills/write-agent-docs/contract.md) | Writes or updates a project's agent docs. Installed in each project |
| [write-agent-skill](skills/write-agent-skill/contract.md) | Writes a skill, or converts one, with a version per model. Installed in each project |
| [add-model-variant](skills/add-model-variant/contract.md) | Adds a model to this repository |

## What a project gets

```
AGENTS.md                      facts and rules for every model
CLAUDE.md                      imports AGENTS.md and the Claude notes
.agents/
  agent-docs.json              which models, which hosts, which files are generated
  models/<variant>.md          how each model should work here
  skill-sources/<skill>/       the skills, one version per model
  format/, tools/              the rules and scripts to keep all this up to date
.claude/skills/, .agents/skills/, .kent/skills/     generated from skill-sources
.grok/rules/model-notes.md, .kimi-code/AGENTS.md    generated from models/, only for Grok and Kimi
```

Commit all of it: the generated folders are what the hosts read. If `.gitignore` covers one of them, `check` says so. `python3 tools/agent_docs.py uninstall --project PATH` removes what the installer wrote and leaves what was edited.

## Privacy

The scan reads the model, the folder and the time of a session from the stores listed in [docs/hosts.md](docs/hosts.md). It opens them read-only, returns no conversation text, and sends nothing anywhere.

## Limits

- The rules come from vendor documentation, host source code and published studies, all listed in [docs/evidence.md](docs/evidence.md). No one has measured these exact texts on these models. Studies of context files in general found better adherence to conventions, not more solved tasks, and disagree on cost.
- What was tried with which model is recorded in [docs/evidence.md](docs/evidence.md#tried-here).

## License

[MIT](LICENSE)
