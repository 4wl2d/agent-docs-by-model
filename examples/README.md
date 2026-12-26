# Example

`parcel-api` is an invented project, written out as a rollout would leave it for three models, without the generated files and marked blocks. Use it to see the size and tone to aim for. Do not copy its facts: the paths, commands and rules exist only here.

| File | Installed as |
|---|---|
| [AGENTS.example.md](parcel-api/AGENTS.example.md) | `AGENTS.md` |
| [notes.claude-opus.md](parcel-api/notes.claude-opus.md) | `.agents/models/claude-opus.md` |
| [notes.gpt-astra.md](parcel-api/notes.gpt-astra.md) | `.agents/models/gpt-astra.md` |
| [notes.local-medium.md](parcel-api/notes.local-medium.md) | `.agents/models/local-medium.md` |
| [skill/contract.md](parcel-api/skill/contract.md) | `.agents/skill-sources/add-carrier-adapter/contract.md` |
| [skill/claude-opus.md](parcel-api/skill/claude-opus.md) | `.agents/skill-sources/add-carrier-adapter/claude-opus.md` |
| [skill/gpt-astra.md](parcel-api/skill/gpt-astra.md) | `.agents/skill-sources/add-carrier-adapter/gpt-astra.md` |
| [skill/local-medium.md](parcel-api/skill/local-medium.md) | `.agents/skill-sources/add-carrier-adapter/local-medium.md` |
| [skill/scripts/new_adapter.py](parcel-api/skill/scripts/new_adapter.py) | `.agents/skill-sources/add-carrier-adapter/scripts/new_adapter.py` |

What to compare:

- Every fact about the project is in `AGENTS.example.md`. The three notes add none. They repeat the check commands, name a fact where that model has to act on it, and otherwise say how to work.
- The three skill versions reach the same result with the same limits, which `contract.md` sets. The Opus and Astra versions say what has to hold. The local version says what to do next, one step at a time, and leaves the fixed sequence to a script.
