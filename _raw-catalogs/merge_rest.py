#!/usr/bin/env python3
"""Merge Rules + Commands + Charts + Frameworks from already-fetched sources."""
import csv, re
from pathlib import Path

BASE = Path("/Users/umair/Documents/Youmair/Skills research")
SKILLS = BASE / "Skills"
TODAY = "2026-05-13"

def slugify(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ============ RULES ============
# Source A: Vercel command.md (single file, sectioned by H3)
VERCEL = Path("/tmp/web-interface-guidelines/command.md")
ANT_SKILL = Path("/Users/umair/.claude/plugins/marketplaces/claude-plugins-official/plugins/frontend-design/skills/frontend-design/SKILL.md")

vercel_text = VERCEL.read_text()
# Split into sections by H3
sections = re.split(r"\n### ", "\n" + vercel_text)[1:]
vercel_rules = {}   # slug -> (category, full_bullet_text)
for sec in sections:
    cat_line, *body = sec.split("\n", 1)
    cat_name = cat_line.strip()
    cat_slug = slugify(cat_name)
    body_text = body[0] if body else ""
    # Each bullet "- " is a rule
    for bullet in re.findall(r"^- (.+?)(?=\n- |\n## |\n### |\Z)", body_text, re.M | re.S):
        bullet = bullet.strip()
        first_phrase = re.split(r"[.:]", bullet, 1)[0].strip()
        slug = slugify(first_phrase)[:60]
        if not slug: continue
        vercel_rules[slug] = (cat_name, bullet)

# Index by partial slug match
def find_vercel_rule(local_slug):
    if local_slug in vercel_rules: return vercel_rules[local_slug]
    # Fuzzy: substring match either way
    for k, v in vercel_rules.items():
        if local_slug in k or k in local_slug:
            return v
    return None

# Anthropic rules — extract the specific guideline line from SKILL.md
ant_text = ANT_SKILL.read_text() if ANT_SKILL.exists() else ""

ANT_RULES_LINES = {
    "pick-one-bold-direction": "intentionality",
    "define-purpose-tone-constraints-differentiation": "Purpose",
    "production-grade-real-code": "production code",
    "distinctive-typography": "display font",
    "dominant-color-plus-sharp-accents": "dominant colors",
    "high-impact-motion-not-scattered": "staggered",
    "css-only-motion-when-html-motion-lib-for-react": "CSS-only motion",
    "css-only-motion-html-motion-lib-react": "CSS-only motion",
    "unexpected-spatial-composition": "Asymmetry",
    "atmospheric-backgrounds": "gradient meshes",
    "ban-ai-slop-fonts": "Inter",
    "ban-purple-on-white-gradient": "purple",
    "vary-across-generations": "Space Grotesk",
    "match-complexity-to-vision": "Maximalist",
    "dont-hold-back": "Don't hold back",
}

def extract_ant(slug):
    needle = ANT_RULES_LINES.get(slug)
    if not needle: return None
    lines = ant_text.splitlines()
    matches = [ln for ln in lines if needle.lower() in ln.lower()]
    return "\n".join(matches) if matches else None

rules_ok = 0
rules_miss = []
for fp in (SKILLS / "rules").glob("*.md"):
    slug = fp.stem
    existing = fp.read_text()
    # Determine source from existing frontmatter
    is_vercel = "vercel-web-interface-guidelines" in existing[:600]
    is_anthropic = "anthropic-frontend-design" in existing[:600]
    if is_vercel:
        result = find_vercel_rule(slug)
        if not result:
            rules_miss.append(slug); continue
        cat, bullet = result
        new_body = f"""---
name: {slug}
type: audit-rule / {slugify(cat)}
category: rules
platforms: [vercel-web-interface-guidelines]
source: https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md
license: MIT
fetched_at: {TODAY}
status: enriched
---

# {slug.replace('-',' ').title()}

**Category:** {cat}

## Rule

- {bullet}

## How to apply

This is one of {len(vercel_rules)} rules in the Vercel Web Interface Guidelines. Use the [vercel-deploy](https://github.com/vercel-labs/agent-skills) skill to audit existing UI code against the full ruleset.
"""
        fp.write_text(new_body)
        rules_ok += 1
    elif is_anthropic:
        snippet = extract_ant(slug)
        new_body = f"""---
name: {slug}
type: design-direction-rule
category: rules
platforms: [anthropic-frontend-design]
source: https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
license: Anthropic custom
fetched_at: {TODAY}
status: enriched
---

# {slug.replace('-',' ').title()}

## Rule (from Anthropic frontend-design SKILL.md)

"""
        if snippet:
            for line in snippet.splitlines():
                new_body += f"> {line.strip()}\n"
        else:
            new_body += "_(No matching line — see full SKILL.md)_\n"
        new_body += "\n## Context\n\nThis is one of 14 design-direction rules in the Anthropic frontend-design skill. It accompanies 11 example tones and a list of banned fonts (Inter, Roboto, Arial, system fonts, Space Grotesk).\n"
        fp.write_text(new_body)
        rules_ok += 1
    else:
        rules_miss.append(slug)


# ============ COMMANDS (MCD) ============
MCD = Path("/tmp/designer-skills")
cmd_ok = 0
cmd_miss = []
for cmd_md in MCD.glob("*/commands/*.md"):
    plugin = cmd_md.parent.parent.name
    cmd_slug = cmd_md.stem
    target_slug = f"{plugin}-{cmd_slug}"
    target = SKILLS / "commands" / f"{target_slug}.md"
    if not target.exists():
        cmd_miss.append(target_slug); continue
    body = cmd_md.read_text()
    fm = f"""---
name: {target_slug}
type: slash-command / {plugin}
category: commands
platforms: [marie-claire-dean-designer-skills]
invocation: /{plugin}:{cmd_slug}
source: https://github.com/Owl-Listener/designer-skills/blob/main/{plugin}/commands/{cmd_slug}.md
license: MIT
fetched_at: {TODAY}
status: enriched
---

# /{plugin}:{cmd_slug}

"""
    target.write_text(fm + body)
    cmd_ok += 1


# ============ CHARTS ============
CHARTS_CSV = Path("/Users/umair/.claude/skills/ui-ux-pro-max/data/charts.csv")
charts_ok, charts_miss = 0, []
csv_rows = {}
with CHARTS_CSV.open() as f:
    for row in csv.DictReader(f):
        chart_name = row["Best Chart Type"].strip()
        slug = slugify(chart_name)
        csv_rows[slug] = row

# Local chart slugs — match by fuzzy
local_charts = sorted([f.stem for f in (SKILLS/"charts").glob("*.md")])
def find_chart(local_slug):
    if local_slug in csv_rows: return csv_rows[local_slug]
    # Try without "-chart"
    s = local_slug.replace("-chart", "")
    for k, v in csv_rows.items():
        if k.startswith(s) or s in k or local_slug in k:
            return v
    return None

for slug in local_charts:
    row = find_chart(slug)
    if not row:
        charts_miss.append(slug); continue
    chart_name = row["Best Chart Type"]
    body = f"""---
name: {slug}
type: chart-type
category: charts
platforms: [ui-ux-pro-max-skill]
source: local ~/.claude/skills/ui-ux-pro-max/data/charts.csv
fetched_at: {TODAY}
status: enriched
---

# {chart_name}

## Use this chart when

- **Data type:** {row.get("Data Type","").strip()}
- **Keywords / signals:** {row.get("Keywords","").strip()}

## Alternative chart types

{row.get("Secondary Options","").strip() or "(none)"}

## Color guidance
{row.get("Color Guidance","").strip()}

## Performance impact
{row.get("Performance Impact","").strip()}

## Accessibility notes
{row.get("Accessibility Notes","").strip()}

## Library recommendation
{row.get("Library Recommendation","").strip()}

## Interactivity level
{row.get("Interactive Level","").strip()}
"""
    (SKILLS / "charts" / f"{slug}.md").write_text(body)
    charts_ok += 1


# ============ FRAMEWORKS (stacks) ============
STACKS_DIR = Path("/Users/umair/.claude/skills/ui-ux-pro-max/data/stacks")
fw_ok, fw_miss = 0, []
local_fw = sorted([f.stem for f in (SKILLS/"frameworks").glob("*.md")])

# CSV files: astro.csv, flutter.csv, etc.
stack_files = {f.stem: f for f in STACKS_DIR.glob("*.csv")}

def find_stack(slug):
    # Direct match
    if slug in stack_files: return stack_files[slug]
    # Strip variants
    for cand in (slug.replace("-", ""), slug.split("-")[0]):
        if cand in stack_files: return stack_files[cand]
    return None

for slug in local_fw:
    csv_path = find_stack(slug)
    if not csv_path:
        fw_miss.append(slug); continue
    fw_name = csv_path.stem
    with csv_path.open() as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    body = f"""---
name: {slug}
type: framework / stack
category: frameworks
platforms: [ui-ux-pro-max-skill]
source: local ~/.claude/skills/ui-ux-pro-max/data/stacks/{fw_name}.csv
guideline_count: {len(rows)}
fetched_at: {TODAY}
status: enriched
---

# {fw_name.replace('-',' ').title()}

{len(rows)} guidelines from the ui-ux-pro-max stack catalog.

"""
    for r in rows:
        guideline = (r.get("Guideline") or r.get("Best Practice") or "").strip()
        cat = (r.get("Category") or "").strip()
        desc = (r.get("Description") or "").strip()
        do = (r.get("Do") or "").strip()
        dont = (r.get("Don't") or "").strip()
        sev = (r.get("Severity") or "").strip()
        docs = (r.get("Docs URL") or "").strip()
        body += f"## {guideline or '(rule)'}\n"
        if cat: body += f"*Category: {cat}"
        if sev: body += f" — {sev}*"
        body += "\n\n"
        if desc: body += f"{desc}\n\n"
        if do:   body += f"**Do:** {do}\n\n"
        if dont: body += f"**Don't:** {dont}\n\n"
        if docs: body += f"[Docs]({docs})\n\n"
    (SKILLS / "frameworks" / f"{slug}.md").write_text(body)
    fw_ok += 1


# ============ Report ============
print(f"Rules:      {rules_ok} enriched; {len(rules_miss)} miss")
for m in rules_miss[:5]: print(f"  miss: {m}")
print(f"Commands:   {cmd_ok} enriched; {len(cmd_miss)} miss")
for m in cmd_miss[:5]: print(f"  miss: {m}")
print(f"Charts:     {charts_ok} enriched; {len(charts_miss)} miss")
for m in charts_miss[:5]: print(f"  miss: {m}")
print(f"Frameworks: {fw_ok} enriched; {len(fw_miss)} miss")
for m in fw_miss[:5]: print(f"  miss: {m}")
