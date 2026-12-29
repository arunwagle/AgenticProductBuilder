"""Create a fresh product repository or check its delivery records. Python 3.9+."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def initialize(root):
    root.mkdir(parents=True, exist_ok=False)
    subprocess.run(["git", "init", "-b", "main", str(root)], check=True)
    (root / "docs").mkdir()
    (root / ".gitignore").write_text(".env\n.env.*\n.DS_Store\n__pycache__/\n.venv/\nnode_modules/\n.apb/.lock\n")
    (root / "README.md").write_text("# " + root.name + "\n\n" + "\n".join(
        f"- [{name.title()}](docs/{name}.md)" for name in
        ("requirements", "plan", "design", "verification")) + "\n")
    sections = {
        "requirements": ["User journey", "Assumptions and exclusions", "Acceptance cases"],
        "plan": ["Baseline", "Dependencies and proof", "Rollback"],
        "design": ["Alternatives and critique", "Five decisions", "Contracts and flow"],
        "verification": ["Environment", "Results by slice", "Gaps and recovery"],
    }
    for name, headings in sections.items():
        (root / "docs" / (name + ".md")).write_text(
            "# " + name.title() + "\n\n" + "\n\n".join("## " + h for h in headings) + "\n")
    (root / "docs/delivery.json").write_text('{"requirements": [], "slices": []}\n')


def check(root, ledger, quiet=False):
    def file(path):
        require(isinstance(path, str) and not Path(path).is_absolute(), "Expected relative path")
        target = (root / path).resolve()
        require(root in target.parents and target.is_file() and target.stat().st_size,
                f"Missing, empty or external file {path}")
        return target

    data = json.loads(file(ledger).read_text())
    requirements, slices = data["requirements"], data["slices"]
    require(isinstance(requirements, list) and requirements and all(
        re.fullmatch(r"R[0-9]+", r) for r in requirements)
        and len(set(requirements)) == len(requirements), "Invalid or duplicate requirements")
    require(isinstance(slices, list), "Expected ordered slices")
    seen, done, covered = set(), set(), set()
    for item in slices:
        key, status = item["id"], item["status"]
        require(re.fullmatch(r"C[0-9]+", key) and key not in seen, f"Invalid or duplicate {key}")
        require(status in ("planned", "active", "blocked", "verified"), f"Invalid status {key}")
        for field in ("needs", "covers", "tests"):
            require(isinstance(item[field], list) and all(isinstance(v, str) and v.strip()
                    for v in item[field]), f"Invalid {field} for {key}")
        require(set(item["needs"]) <= seen, f"Missing or out-of-order dependency for {key}")
        require(item["covers"] and set(item["covers"]) <= set(requirements)
                and item["tests"], f"Invalid coverage or tests for {key}")
        seen.add(key)
        covered.update(item["covers"])
        if status == "verified":
            require(set(item["needs"]) <= done, f"Unverified dependency for {key}")
            for path in item["tests"]:
                file(path)
            require(re.search(r"\b" + key + r"\b", file(item["proof"]).read_text()),
                    f"Missing proof entry for {key}")
            done.add(key)
    require(covered == set(requirements), f"Unmapped requirements {set(requirements) - covered}")
    if not quiet:
        print(f"{len(done)}/{len(seen)} slices marked verified. Evidence quality requires review.")
    return 0 if done == seen else 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "check"))
    parser.add_argument("directory", type=Path)
    parser.add_argument("--ledger", default="docs/delivery.json")
    args = parser.parse_args()
    try:
        if args.action == "init":
            initialize(args.directory.absolute())
            return 0
        return check(args.directory.resolve(), args.ledger)
    except (OSError, ValueError, TypeError, KeyError, RuntimeError, subprocess.CalledProcessError) as error:
        print(f"Project error — {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
