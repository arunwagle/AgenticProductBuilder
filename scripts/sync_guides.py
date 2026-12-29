"""Bundle the published phase guides for disconnected skill installs."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "skills/agentic-product-builder/references/step-guide.md"


def bundle():
    pages = sorted((ROOT / "docs/lifecycle").glob("[0-9][0-9]-*.md"))
    if len(pages) != 15:
        raise ValueError("Expected 15 phase guides")
    sections = []
    for page in pages:
        lines = page.read_text().splitlines()
        sections.append("\n".join(line for line in lines
                                 if "[All 15 phases](README.md)" not in line).strip())
    return "<!-- Generated from docs/lifecycle by scripts/sync_guides.py -->\n\n" + "\n\n".join(sections) + "\n"


if __name__ == "__main__":
    OUTPUT.write_text(bundle())
