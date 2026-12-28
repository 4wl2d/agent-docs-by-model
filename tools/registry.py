"""Which variant a model gets, and why. Data: registry/models.json."""
import json
import re
from pathlib import Path

from notes import normalise

REPO = Path(__file__).resolve().parent.parent
DATA = json.loads((REPO / "registry/models.json").read_text(encoding="utf-8"))
VARIANTS, GRADES, FORMERLY = DATA["variants"], DATA["grades"], DATA["formerly"]


def resolve(model: str, placed: dict = {}) -> dict:
    """{"variant", "grade", "fit", "why"} for a model id in any host's spelling. placed: what a project chose by hand."""
    name = normalise(model)
    if name in placed:
        return {"variant": placed[name], "grade": VARIANTS[placed[name]]["grade"], "fit": "placed", "why": "Placed by hand in this project."}
    rows = [(variant, row) for variant, entry in VARIANTS.items() for row in entry["models"]]
    for variant, row in sorted(rows, key=lambda r: r[1]["fit"] == "name"):      # stable, so the order of the file decides among equals
        if re.search(row["pattern"], name):
            return {"variant": variant, "grade": VARIANTS[variant]["grade"], "fit": row["fit"], "why": row.get("why", "")}
    raise LookupError(model)


def current(name: str) -> str:
    """Today's name of a variant, or an empty string."""
    name = FORMERLY.get(name, name)
    return name if name in VARIANTS else ""


def table() -> dict:
    """What a project's manifest stores, so that its own scripts can place a model.

    Without the pattern that takes every other id: there the host is the better clue.
    """
    return {variant: {"label": entry["label"], "grade": entry["grade"], "models": [r["pattern"] for r in entry["models"] if r["fit"] != "name"],
                      "by_name": [r["pattern"] for r in entry["models"] if r["fit"] == "name" and r["pattern"] != "."]}
            for variant, entry in VARIANTS.items()}
