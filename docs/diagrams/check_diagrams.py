# Author: Victor Ibhafidon
# Date: 2 January 2027
# Purpose: Verify diagram images exist and have a source file beside them.
# Connections: Run by .github/workflows/diagram-check.yml; checks docs/diagrams/ and markdown image links.
import re, sys
from pathlib import Path
root = Path(__file__).resolve().parents[2] if Path(__file__).parent.name == "diagrams" else Path.cwd()
errors = []
diag = root / "docs" / "diagrams"
for png in sorted(diag.glob("*.png")) if diag.exists() else []:
    if not any(png.with_suffix(e).exists() for e in (".mmd", ".dbml", ".txt")):
        errors.append(f"missing source for {png.relative_to(root)}")
for md in root.rglob("*.md"):
    if "node_modules" in md.parts or ".git" in md.parts:
        continue
    for alt, target in re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", md.read_text(errors="ignore")):
        if "diagrams/" in target and not target.startswith("http"):
            if not (md.parent / target.split("#")[0]).resolve().exists():
                errors.append(f"broken image {target} in {md.relative_to(root)}")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("diagram check passed")
