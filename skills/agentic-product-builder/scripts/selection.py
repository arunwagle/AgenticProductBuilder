"""Check per-operation choices against the cost and suitability evidence supplied."""
from math import isfinite

from project import require

POLICY = ("Use existing defaults for routine decisions. Prefer deterministic code for fixed rules. "
          "For MVP product LLM tasks default to the OpenAI API through the official SDK. "
          "Respect explicit provider, offline and privacy constraints. Compare light models first. "
          "Use the least expensive suitable model and existing connector per task, counting retries, "
          "fees and usage. Justify escalation with quality, capability or reliability evidence. "
          "Use current authorized pricing. Unknown cost is not zero. Never assume permission to spend.")


def described(value):
    return isinstance(value, str) and bool(value.strip())


def economical(candidates, choice, reason=None):
    require(choice in candidates, "Select an eligible option")
    for value in candidates.values():
        require(value is None or (type(value) in (int, float) and isfinite(value) and value >= 0),
                "Use comparable nonnegative costs or null for unknown")
    selected = candidates[choice]
    known = [value for value in candidates.values() if value is not None]
    if selected is not None:
        require(selected == min(known), "Select the lowest cost suitable option")
    if len(known) != len(candidates):
        require(described(reason), "Explain unknown prices and bound any spend")
        require(selected is not None or not known, "Prefer a priced suitable option")


def model_routes(row, mode):
    routes = row.get("models")
    if row["status"] == "na":
        require(not routes, "Excluded inference cannot have model routes")
        return []
    require(isinstance(routes, list) and routes, "Step 37 needs per-task model choices")
    seen = set()
    for route in routes:
        task = route["task"]
        require(described(task) and task not in seen, "Supply a unique model task")
        seen.add(task)
        provider = route.setdefault("provider", "OpenAI API")
        require(described(provider) and described(route["evidence"]), "Missing provider or evidence")
        if mode == "mvp" and provider != "OpenAI API":
            require(described(route.get("override")), "Explain the explicit provider or data constraint")
        options = route["options"]
        require(isinstance(options, dict) and options, "Supply model candidates")
        eligible = {}
        for model, details in options.items():
            require(described(model) and type(details["fits"]) is bool and described(details["reason"]),
                    "Document each model's task fit")
            if details["fits"]:
                eligible[model] = details["cost"]
        economical(eligible, route["choice"], route.get("uncertainty"))
        if len(options) == 1 or route.get("advanced"):
            require(described(route.get("justification")), "Explain why lighter options cannot meet the task")
    return routes
