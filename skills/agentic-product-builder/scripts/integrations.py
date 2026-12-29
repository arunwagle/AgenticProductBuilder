"""Check reported MCP discovery and reuse decisions. Never connect to a service."""
from project import require
from selection import economical

HOSTS = {"Codex", "Cursor", "Claude", "Databricks"}
POLICY = ("Before any integration, discover existing MCP tools or managed connectors for the "
          "exact operation across Codex, Cursor, Claude and Databricks. Verify target availability "
          "and least privilege. Never implement a custom connector. Use a labeled local fallback "
          "or report a blocker if no approved connector fits.")


def check_inventory(row):
    entries = row.get("integrations")
    require(isinstance(entries, list), "Step 18 needs an integrations array")
    if not entries:
        reason = row.get("no_integrations")
        require(isinstance(reason, str) and reason.strip(), "Explain why no integration is needed")
        return dict(integrations=[], no_integrations=reason)
    seen = set()
    for entry in entries:
        for key in ("operation", "scope", "evidence"):
            require(isinstance(entry.get(key), str) and entry[key].strip(), f"Missing {key}")
        op = entry["operation"]
        require(op not in seen, f"Duplicate integration operation {op}")
        seen.add(op)
        hosts = entry["hosts"]
        require(set(hosts) == HOSTS, "Include Codex, Cursor, Claude and Databricks")
        for finding in hosts.values():
            require(finding["status"] in ("verified", "candidate", "unavailable", "unknown")
                    and isinstance(finding["detail"], str) and finding["detail"].strip(),
                    "Record connector findings or an access limitation")
        choice = entry["choice"]
        eligible = {host: finding["cost"] for host, finding in hosts.items()
                    if finding["status"] == "verified"}
        if eligible:
            economical(eligible, choice, entry.get("uncertainty"))
        require(choice == "local" or (choice in HOSTS and hosts[choice]["status"] == "verified"),
                "Select a verified existing connector or a local fallback")
    return dict(integrations=entries)


def check_usage(row, inventory):
    if not inventory:
        return {}
    expected = {item["operation"]: item["choice"] for item in inventory}
    require(row["status"] != "na" and row.get("uses") == expected,
            "Match step 18 selections or reopen phase 3 for updated discovery")
    return dict(uses=expected)
