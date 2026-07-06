#!/usr/bin/env python3
"""Merge style content from three clean sources into Skills/styles/:
  1. TypeUI (bergside/awesome-design-skills, MIT) — SKILL.md + DESIGN.md per skill
  2. ui-ux-pro-max-skill local install — row metadata from data/styles.csv
  3. Anthropic frontend-design — quoted tone snippets from SKILL.md

Strict policy: skills with NO clean source are LEFT AS STUBS and reported,
never auto-filled with synthesized content.
"""
import csv
import re
from pathlib import Path

BASE = Path("/Users/umair/Documents/Youmair/Skills research")
STYLES = BASE / "Skills" / "styles"
TYPEUI = Path("/tmp/awesome-design-skills/skills")
CSV_PATH = Path("/Users/umair/.claude/skills/ui-ux-pro-max/data/styles.csv")
ANT_SKILL = Path("/Users/umair/.claude/plugins/marketplaces/claude-plugins-official/plugins/frontend-design/skills/frontend-design/SKILL.md")
TODAY = "2026-05-13"


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ---------- Load ui-ux-pro-max CSV indexed by slug-of-Style-Category ----------
upm_rows = {}
with CSV_PATH.open() as f:
    reader = csv.reader(f)
    headers = next(reader)
    for row in reader:
        if len(row) > 1:
            slug = slugify(row[1])
            upm_rows[slug] = dict(zip(headers, row))

# ---------- Load Anthropic SKILL.md and split into tone-snippets ----------
ant_text = ANT_SKILL.read_text() if ANT_SKILL.exists() else ""
# The tones are mentioned in the SKILL.md prose. Map our slug → search-phrase to extract relevant lines.
ANTHROPIC_TONE_LINES = {
    "brutally-minimal":       "brutally minimal",
    "maximalist-chaos":       "maximalist chaos",
    "retro-futurism":         "retro-futuristic",
    "organic-natural":        "organic / natural",
    "luxury-refined":         "luxury / refined",
    "playful-toy-like":       "playful / toy-like",
    "editorial-magazine":     "editorial / magazine",
    "brutalist-raw":          "brutalist / raw",
    "art-deco-geometric":     "art deco / geometric",
    "soft-pastel":            "soft pastel",
    "industrial-utilitarian": "industrial / utilitarian",
}


def extract_anthropic_snippet(slug):
    """Pull the line(s) from Anthropic SKILL.md that mention this tone."""
    needle = ANTHROPIC_TONE_LINES.get(slug)
    if not needle or not ant_text:
        return None
    lines = ant_text.splitlines()
    matches = [ln for ln in lines if needle.lower() in ln.lower()]
    return "\n".join(matches) if matches else None


# ---------- Preserve original frontmatter ----------
def get_existing_frontmatter(slug):
    p = STYLES / f"{slug}.md"
    if not p.exists():
        return None
    txt = p.read_text()
    parts = txt.split("---", 2)
    if len(parts) >= 3 and parts[0].strip() == "":
        return "---" + parts[1] + "---", parts[2]
    return None


# ---------- Compose final file body ----------
def build_body(slug, name, has_typeui, has_upm, has_anthropic):
    parts = []
    parts.append(f"# {name}\n")

    # ui-ux-pro-max CSV table
    if has_upm:
        row = upm_rows[slug]
        parts.append("\n## Source Profile — ui-ux-pro-max-skill\n")
        parts.append("| Field | Value |\n|---|---|")
        for col in [
            "Style Category", "Type", "Keywords",
            "Primary Colors", "Secondary Colors", "Effects & Animation",
            "Best For", "Do Not Use For",
            "Light Mode ✓", "Dark Mode ✓",
            "Performance", "Accessibility", "Mobile-Friendly",
            "Conversion-Focused", "Framework Compatibility",
            "Era/Origin", "Complexity",
            "AI Prompt Keywords", "CSS/Technical Keywords",
            "Implementation Checklist", "Design System Variables",
        ]:
            val = row.get(col, "")
            # Escape pipes that would break the table
            val_safe = val.replace("|", "\\|").replace("\n", " ")
            parts.append(f"| {col} | {val_safe} |")
        parts.append("")

    # Anthropic snippet
    if has_anthropic:
        snippet = extract_anthropic_snippet(slug)
        if snippet:
            parts.append("\n## Source Reference — Anthropic frontend-design SKILL.md")
            parts.append("> Line(s) from SKILL.md referencing this tone:")
            parts.append("")
            for line in snippet.splitlines():
                parts.append(f"> {line.strip()}")
            parts.append("")
            parts.append("(see [full SKILL.md](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md))")

    # TypeUI SKILL.md + DESIGN.md
    if has_typeui:
        skill_path = TYPEUI / slug / "SKILL.md"
        design_path = TYPEUI / slug / "DESIGN.md"
        if skill_path.exists():
            parts.append("\n---\n## SKILL.md (TypeUI — agent procedure)\n")
            parts.append(skill_path.read_text())
        if design_path.exists():
            parts.append("\n---\n## DESIGN.md (TypeUI — design tokens)\n")
            parts.append(design_path.read_text())

    return "\n".join(parts)


# ---------- Compose frontmatter with status + sources ----------
def build_frontmatter(slug, name, sources):
    src_lines = []
    if "typeui" in sources:
        src_lines.append(f"  - https://github.com/bergside/awesome-design-skills/tree/main/skills/{slug}")
    if "ui-ux-pro-max-skill" in sources:
        src_lines.append("  - local: ~/.claude/skills/ui-ux-pro-max/data/styles.csv")
    if "anthropic-frontend-design" in sources:
        src_lines.append("  - https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md")
    srcs = "\n".join(src_lines) if src_lines else "  []"
    license_line = "MIT" if "typeui" in sources else "varies (see source)"
    return f"""---
name: {slug}
type: style
category: styles
platforms: {sources}
url_sources:
{srcs}
license: {license_line}
fetched_at: {TODAY}
status: enriched
---
"""


# ---------- Build the local style index ----------
local_slugs = sorted([f.stem for f in STYLES.glob("*.md")])
typeui_slugs = set(d.name for d in TYPEUI.iterdir() if d.is_dir())

ok_typeui_plus_upm = []
ok_typeui_only = []
ok_upm_only = []
ok_anthropic_only = []
half_cooked = []

for slug in local_slugs:
    in_ty = slug in typeui_slugs
    in_upm = slug in upm_rows
    in_ant = slug in ANTHROPIC_TONE_LINES

    sources = []
    if in_ty: sources.append("typeui")
    if in_upm: sources.append("ui-ux-pro-max-skill")
    if in_ant: sources.append("anthropic-frontend-design")

    if not sources:
        half_cooked.append(slug)
        continue

    # Pull display name from existing stub frontmatter
    existing = (STYLES / f"{slug}.md").read_text()
    m = re.search(r"^# (.+)$", existing, re.M)
    name = m.group(1) if m else slug.replace("-", " ").title()

    body = build_body(slug, name, in_ty, in_upm, in_ant)
    fm = build_frontmatter(slug, name, sources)
    (STYLES / f"{slug}.md").write_text(fm + "\n" + body + "\n")

    if in_ty and in_upm: ok_typeui_plus_upm.append(slug)
    elif in_ty:          ok_typeui_only.append(slug)
    elif in_upm:         ok_upm_only.append(slug)
    elif in_ant:         ok_anthropic_only.append(slug)

print(f"TypeUI + ui-ux-pro-max  (both sources):     {len(ok_typeui_plus_upm)}")
for s in ok_typeui_plus_upm: print(f"    {s}")
print(f"\nTypeUI only:                                {len(ok_typeui_only)}")
print(f"ui-ux-pro-max only:                         {len(ok_upm_only)}")
print(f"Anthropic-tone only (light enrichment):     {len(ok_anthropic_only)}")
for s in ok_anthropic_only: print(f"    {s}")
print(f"\nHALF-COOKED — left as stubs, untouched:     {len(half_cooked)}")
for s in half_cooked: print(f"    {s}")
print(f"\nTotal enriched: {len(ok_typeui_plus_upm) + len(ok_typeui_only) + len(ok_upm_only) + len(ok_anthropic_only)}/{len(local_slugs)}")
