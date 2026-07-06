#!/usr/bin/env python3
"""Merge VoltAgent/awesome-design-md DESIGN.md files into Skills/industries/.
Each output file = our existing frontmatter + the upstream DESIGN.md body.
"""
from pathlib import Path

BASE = Path("/Users/umair/Documents/Youmair/Skills research")
INDUSTRIES = BASE / "Skills" / "industries"
REPO = Path("/tmp/awesome-design-md/design-md")
TODAY = "2026-05-13"

# Repo-slug → our-slug mapping (where they differ)
SLUG_MAP = {
    "linear.app": "linear",
    "mistral.ai": "mistral-ai",
    "opencode.ai": "opencode",
    "runwayml": "runway",
    "together.ai": "together-ai",
    "x.ai": "xai",
    "claude": "claude-brand",
    "lovable": "lovable-brand",
    "voltagent": "voltagent-brand",
}

count_replaced = 0
count_missing_stub = 0
missing_stubs = []

for repo_dir in sorted(REPO.iterdir()):
    if not repo_dir.is_dir():
        continue
    repo_slug = repo_dir.name
    target_slug = SLUG_MAP.get(repo_slug, repo_slug)
    design_md_path = repo_dir / "DESIGN.md"
    if not design_md_path.exists():
        print(f"  ! No DESIGN.md in {repo_slug}")
        continue
    upstream_body = design_md_path.read_text()
    upstream_size = len(upstream_body)

    target_file = INDUSTRIES / f"{target_slug}.md"
    if not target_file.exists():
        count_missing_stub += 1
        missing_stubs.append(target_slug)
        # Create with minimal frontmatter
        frontmatter = f"""---
name: {target_slug}
type: brand-system
category: industries
platforms: [voltagent-awesome-design-md]
source_repo: https://github.com/VoltAgent/awesome-design-md/tree/main/design-md/{repo_slug}
license: MIT (upstream)
fetched_at: {TODAY}
status: downloaded
---

"""
        target_file.write_text(frontmatter + upstream_body)
        count_replaced += 1
        continue

    # Read existing stub, extract our frontmatter, prepend it to upstream body
    existing = target_file.read_text()
    # Pull just the frontmatter block (first --- ... ---)
    parts = existing.split("---", 2)
    if len(parts) >= 3 and parts[0].strip() == "":
        fm_block = "---" + parts[1] + "---"
        # Add a fetched_at marker if not present
        if "fetched_at:" not in fm_block:
            fm_block = fm_block.replace(
                f"date_added: {TODAY}",
                f"date_added: {TODAY}\nfetched_at: {TODAY}\nsource_repo: https://github.com/VoltAgent/awesome-design-md/tree/main/design-md/{repo_slug}\nlicense: MIT (upstream)\nstatus: downloaded"
            )
    else:
        fm_block = f"""---
name: {target_slug}
type: brand-system
category: industries
platforms: [voltagent-awesome-design-md]
source_repo: https://github.com/VoltAgent/awesome-design-md/tree/main/design-md/{repo_slug}
license: MIT (upstream)
fetched_at: {TODAY}
status: downloaded
---"""

    new_content = fm_block + "\n\n" + upstream_body
    target_file.write_text(new_content)
    count_replaced += 1
    print(f"  ✓ {repo_slug:25s} → {target_slug:25s} ({upstream_size:>6,} bytes)")

print()
print(f"Replaced: {count_replaced}")
print(f"Created (no stub existed): {count_missing_stub}")
if missing_stubs:
    print(f"Slugs that had no prior stub: {missing_stubs}")
