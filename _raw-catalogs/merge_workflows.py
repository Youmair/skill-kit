#!/usr/bin/env python3
"""Merge workflow content from three clean sources into Skills/workflows/:
  1. MC Dean designer-skills (Owl-Listener, MIT) — 87 SKILL.md files
  2. ui-ux-pro-max ux-guidelines.csv — 18 categorized rule groups
  3. explainx-* registry skills — clone upstream GitHub repos
"""
import csv
import re
import shutil
import subprocess
from pathlib import Path

BASE = Path("/Users/umair/Documents/Youmair/Skills research")
WORKFLOWS = BASE / "Skills" / "workflows"
MCD_REPO = Path("/tmp/designer-skills")
UPM_CSV = Path("/Users/umair/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv")
TODAY = "2026-05-13"


# ---------- Source 1: MCD skills (87) ----------
def merge_mcd():
    count = 0
    for skill_md in MCD_REPO.glob("*/skills/*/SKILL.md"):
        plugin = skill_md.parent.parent.parent.name
        slug = skill_md.parent.name
        target = WORKFLOWS / f"{slug}.md"
        if not target.exists():
            continue
        body = skill_md.read_text()
        fm = f"""---
name: {slug}
type: workflow / {plugin}
category: workflows
platforms: [marie-claire-dean-designer-skills]
source_repo: https://github.com/Owl-Listener/designer-skills/blob/main/{plugin}/skills/{slug}/SKILL.md
license: MIT
fetched_at: {TODAY}
status: enriched
---

"""
        target.write_text(fm + body)
        count += 1
    return count


# ---------- Source 2: ui-ux-pro-max ux-guidelines.csv (18 categories) ----------
def merge_upm():
    # Group rows by Category, then write one md per category
    rows_by_cat = {}
    with UPM_CSV.open() as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        for row in reader:
            cat = row.get("Category", "").strip()
            if not cat: continue
            slug = "ux-" + re.sub(r"[^a-z0-9]+", "-", cat.lower()).strip("-")
            rows_by_cat.setdefault(slug, (cat, [])).list_extend = None
            rows_by_cat[slug][1].append(row)

    count = 0
    for slug, (cat_name, rows) in rows_by_cat.items():
        target = WORKFLOWS / f"{slug}.md"
        if not target.exists():
            continue
        fm = f"""---
name: {slug}
type: ux-guideline
category: workflows
platforms: [ui-ux-pro-max-skill]
source: local ~/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv
fetched_at: {TODAY}
status: enriched
---

# UX Guidelines — {cat_name}

{len(rows)} rules in this category.

"""
        for r in rows:
            rule_name = r.get("Rule Name") or r.get("Guideline") or r.get("Name") or ""
            content_cols = [c for c in headers if c not in ("Category", "Rule Name", "Guideline", "Name")]
            details = []
            for c in content_cols:
                v = r.get(c, "").strip()
                if v: details.append(f"- **{c}**: {v}")
            fm += f"## {rule_name}\n\n" + "\n".join(details) + "\n\n"
        target.write_text(fm)
        count += 1
    return count


# ---------- Source 3: explainx-* registry skills (try clone+extract) ----------
EXPLAINX_REPOS = {
    "explainx-caveman":              ("JuliusBrussee", "caveman", "caveman"),
    "explainx-frontend-design":      ("anthropics", "claude-code", "frontend-design"),
    "explainx-premium-frontend-ui":  ("github", "awesome-copilot", "premium-frontend-ui"),
    "explainx-premortem":            ("parcadei", "continuous-claude-v3", "premortem"),
    "explainx-grill-me":             ("mattpocock", "skills", "grill-me"),
    "explainx-ui-animation":         ("mblode", "agent-skills", "ui-animation"),
    "explainx-caveman-review":       ("JuliusBrussee", "caveman", "caveman-review"),
    "explainx-ml-paper-writing":     ("davila7", "claude-code-templates", "ml-paper-writing"),
    "explainx-seo-geo":              ("whyashthakker", "agent-skills-marketing", "seo-geo"),
    "explainx-senior-frontend":      ("alirezarezvani", "claude-skills", "senior-frontend"),
    "explainx-high-end-visual-design": (None, None, None),  # repo unknown
}


def merge_explainx():
    count_ok = 0
    count_fail = 0
    failures = []
    cloned = {}
    for slug, (owner, repo, skill) in EXPLAINX_REPOS.items():
        target = WORKFLOWS / f"{slug}.md"
        if not target.exists():
            continue
        if owner is None:
            failures.append((slug, "repo location unknown"))
            count_fail += 1
            continue
        # Clone (cache by owner/repo)
        cache_key = f"{owner}_{repo}"
        if cache_key not in cloned:
            clone_path = Path(f"/tmp/explainx_{cache_key}")
            if not clone_path.exists():
                r = subprocess.run(
                    ["git", "clone", "--depth", "1", f"https://github.com/{owner}/{repo}.git", str(clone_path)],
                    capture_output=True, text=True, timeout=60,
                )
                if r.returncode != 0:
                    failures.append((slug, f"clone failed: {r.stderr.strip()[:60]}"))
                    count_fail += 1
                    cloned[cache_key] = None
                    continue
            cloned[cache_key] = clone_path
        if cloned[cache_key] is None:
            failures.append((slug, "clone previously failed"))
            count_fail += 1
            continue
        # Find SKILL.md inside the repo matching the skill name
        clone_path = cloned[cache_key]
        candidates = list(clone_path.rglob(f"*{skill}*/SKILL.md")) + list(clone_path.rglob(f"{skill}.md"))
        candidates = [c for c in candidates if ".git" not in c.parts]
        if not candidates:
            # Fallback: any SKILL.md whose path contains the skill name
            candidates = [p for p in clone_path.rglob("SKILL.md") if skill in str(p).lower()]
        if not candidates:
            failures.append((slug, f"no SKILL.md found for '{skill}' in {owner}/{repo}"))
            count_fail += 1
            continue
        body = candidates[0].read_text()
        rel_path = str(candidates[0].relative_to(clone_path))
        fm = f"""---
name: {slug}
type: registry-skill
category: workflows
platforms: [explainx-ai-registry]
source_repo: https://github.com/{owner}/{repo}/blob/HEAD/{rel_path}
upstream_skill: {owner}/{repo}/{skill}
install: npx skills install {owner}/{repo}/{skill}
license: see upstream repo
fetched_at: {TODAY}
status: enriched
---

"""
        target.write_text(fm + body)
        count_ok += 1
    return count_ok, count_fail, failures


# ---------- Run all three ----------
mcd_count = merge_mcd()

# Fix the merge_upm — recursive bug
def merge_upm_v2():
    rows_by_cat = {}
    with UPM_CSV.open() as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        for row in reader:
            cat = row.get("Category", "").strip()
            if not cat: continue
            slug = "ux-" + re.sub(r"[^a-z0-9]+", "-", cat.lower()).strip("-")
            if slug not in rows_by_cat:
                rows_by_cat[slug] = (cat, [])
            rows_by_cat[slug][1].append(row)
    count = 0
    for slug, (cat_name, rows) in rows_by_cat.items():
        target = WORKFLOWS / f"{slug}.md"
        if not target.exists():
            continue
        fm = f"""---
name: {slug}
type: ux-guideline
category: workflows
platforms: [ui-ux-pro-max-skill]
source: local ~/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv
fetched_at: {TODAY}
status: enriched
---

# UX Guidelines — {cat_name}

{len(rows)} rules in this category.

"""
        for r in rows:
            rule_name = (r.get("Rule Name") or r.get("Guideline") or r.get("Name") or "").strip()
            details = []
            for c, v in r.items():
                if c in ("Category",) or not v or not v.strip(): continue
                vs = v.strip().replace("|","\\|").replace("\n"," ")
                details.append(f"- **{c}**: {vs}")
            fm += f"## {rule_name or 'rule'}\n\n" + "\n".join(details) + "\n\n"
        target.write_text(fm)
        count += 1
    return count

upm_count = merge_upm_v2()
ex_ok, ex_fail, ex_failures = merge_explainx()

print(f"\n=== Results ===")
print(f"MC Dean skills merged:                   {mcd_count} / 87")
print(f"ui-ux-pro-max UX guidelines merged:      {upm_count} / 18")
print(f"explainx-* skills merged:                {ex_ok} / 11")
print(f"explainx-* skills FAILED:                {ex_fail}")
for slug, reason in ex_failures:
    print(f"    {slug}: {reason[:80]}")
print(f"\nTotal enriched: {mcd_count + upm_count + ex_ok} / 116")
