"""Which variant a model gets, and why. Data: registry/models.json."""
import json
import re
from pathlib import Path

from notes import normalise

REPO = Path(__file__).resolve().parent.parent
DATA = json.loads((REPO / "registry/models.json").read_text(encoding="utf-8"))
VARIANTS = DATA["variants"]


def resolve(model: str) -> dict:
    """{"variant", "fit", "why"} for a model id in any host's spelling."""
    name = normalise(model)
    for variant, entry in VARIANTS.items():
        for row in entry["models"]:
            if re.search(row["pattern"], name):
                return {"variant": variant, "fit": row["fit"], "why": row.get("why", "")}
    raise LookupError(model)


def known(model: str) -> bool:
    """False when a catch-all placed the model, so a person or agent should look."""
    return not resolve(model)["variant"].startswith(("hosted-", "local-small")) and resolve(model)["fit"] != "family"


def project_entry(variant: str) -> dict:
    """What a project's manifest stores about a variant."""
    entry = VARIANTS[variant]
    return {"label": entry["label"], "explicitness": entry["explicitness"], "local": entry["local"],
            "models": [row["pattern"] for row in entry["models"]]}
