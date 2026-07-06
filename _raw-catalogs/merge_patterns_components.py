#!/usr/bin/env python3
"""Merge Patterns + Components: designmd.ai fetches + ui-ux-pro-max products.csv."""
import csv, re, time, urllib.request, urllib.error
from pathlib import Path

BASE = Path("/Users/umair/Documents/Youmair/Skills research")
PATTERNS = BASE / "Skills" / "patterns"
COMPONENTS = BASE / "Skills" / "components"
PRODUCTS_CSV = Path("/Users/umair/.claude/skills/ui-ux-pro-max/data/products.csv")
TODAY = "2026-05-13"


def slugify(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def fetch_designmd(user, slug, max_retries=2):
    url = f"https://designmd.ai/api/v1/kits/{user}/{slug}/download"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (knowledge-base fetcher)"})
    for attempt in range(max_retries):
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                return r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < max_retries - 1:
                wait = 30 * (attempt + 1)
                print(f"        [429 wait {wait}s]", flush=True)
                time.sleep(wait)
                continue
            return f"__HTTP_{e.code}__"
        except Exception as e:
            return f"__ERR__:{e}"
    return "__EXHAUSTED__"


# ============ DESIGNMD PATTERNS (chef-uploaded) ============
DESIGNMD_PATTERNS = {
    "questui":                          ("chef", "questui"),
    "thoughtstream":                    ("chef", "thoughtstream"),
    "createspace":                      ("chef", "createspace"),
    "feedloop":                         ("chef", "feedloop"),
    "command-center":                   ("frknaykc", "command-center"),
    "touchflow":                        ("chef", "touchflow"),
    "pipelinepro":                      ("chef", "pipelinepro"),
    "micropost":                        ("chef", "micropost"),
    "threadweave":                      ("chef", "threadweave"),
    "storysnap":                        ("chef", "storysnap"),
    "swipecard":                        ("chef", "swipecard"),
    "block-canvas":                     ("chef", "block-canvas"),
    "design-multiplay":                 ("chef", "design-multiplay"),
    "teamsync":                         ("chef", "teamsync"),
    "team-blue":                        ("chef", "team-blue"),
    "insightdeck":                      ("chef", "insightdeck"),
    "starchart":                        ("chef", "starchart"),
    "metric-flow":                      ("chef", "metric-flow"),
    "minidash":                         ("chef", "minidash"),
    "maptrack":                         ("chef", "maptrack"),
    "cloudpulse":                       ("chef", "cloudpulse"),
    "adminforge":                       ("chef", "adminforge"),
    "bookingflow":                      ("chef", "bookingflow"),
    "motionkit":                        ("chef", "motionkit-design-system"),
    "docuforge":                        ("chef", "docuforge"),
    "design-documentation-production":  ("brunopetrovic", "design-documentation-production"),
    "navihero":                         ("brunopetrovic", "navihero"),
    "tactile-analytics":                ("brunopetrovic", "tactile-analytics-interface"),
    "notipulse":                        ("chef", "notipulse"),
}

DESIGNMD_COMPONENTS = {
    "chatbubble":      ("chef", "chatbubble"),
    "green-chat":      ("chef", "green-chat"),
    "pureform":        ("chef", "pureform"),
    "dropzone":        ("chef", "dropzone"),
    "notipulse-component": ("chef", "notipulse"),
}


def fetch_and_save(target_dir, slug, user, real, type_label):
    target = target_dir / f"{slug}.md"
    if not target.exists(): return None
    existing = target.read_text()
    if "status: downloaded" in existing[:600] or "status: enriched" in existing[:600]:
        return "skip"
    body = fetch_designmd(user, real)
    if body.startswith("__"):
        return "fail:" + body[:20]
    fm = f"""---
name: {slug}
type: {type_label} / designmd-ai-community
category: {target_dir.name}
platforms: [designmd-ai]
source_url: https://designmd.ai/{user}/{real}
download_endpoint: https://designmd.ai/api/v1/kits/{user}/{real}/download
license: per-kit (MIT/CC0/CC-BY/CC-BY-SA)
fetched_at: {TODAY}
status: enriched
---

{body}
"""
    target.write_text(fm)
    return f"ok:{len(body)}"


print("=== Patterns: designmd.ai fetches ===")
p_ok, p_fail = 0, []
for slug, (user, real) in DESIGNMD_PATTERNS.items():
    r = fetch_and_save(PATTERNS, slug, user, real, "ux-pattern")
    if r and r.startswith("ok"):
        size = int(r.split(":")[1])
        print(f"  ✓ {slug:35s} ({size:,} bytes)", flush=True)
        p_ok += 1
        time.sleep(4)
    elif r == "skip":
        print(f"  - {slug:35s} (already enriched)")
    elif r:
        print(f"  ! {slug:35s} {r}")
        p_fail.append((slug, r))
        time.sleep(2)

print("\n=== Components: designmd.ai fetches ===")
c_ok, c_fail = 0, []
for slug, (user, real) in DESIGNMD_COMPONENTS.items():
    r = fetch_and_save(COMPONENTS, slug, user, real, "component")
    if r and r.startswith("ok"):
        size = int(r.split(":")[1])
        print(f"  ✓ {slug:35s} ({size:,} bytes)", flush=True)
        c_ok += 1
        time.sleep(4)
    elif r == "skip":
        print(f"  - {slug:35s} (already enriched)")
    elif r:
        print(f"  ! {slug:35s} {r}")
        c_fail.append((slug, r))
        time.sleep(2)


# ============ ui-ux-pro-max product-type PATTERNS (from products.csv) ============
print("\n=== Patterns: ui-ux-pro-max products.csv enrichment ===")
csv_rows = {}
with PRODUCTS_CSV.open() as f:
    for row in csv.DictReader(f):
        slug = slugify(row["Product Type"])
        csv_rows[slug] = row

upm_ok, upm_miss = 0, []
local = sorted([f.stem for f in PATTERNS.glob("*.md")])
for slug in local:
    if slug in DESIGNMD_PATTERNS: continue  # already handled
    existing = (PATTERNS/f"{slug}.md").read_text()
    if "status: enriched" in existing[:600]: continue
    if slug not in csv_rows:
        upm_miss.append(slug); continue
    row = csv_rows[slug]
    pt = row["Product Type"]
    body = f"""---
name: {slug}
type: ux-pattern / product-type
category: patterns
platforms: [ui-ux-pro-max-skill]
source: local ~/.claude/skills/ui-ux-pro-max/data/products.csv
fetched_at: {TODAY}
status: enriched
---

# {pt}

## Keywords / signals
{row.get("Keywords","").strip()}

## Primary style recommendation
{row.get("Primary Style Recommendation","").strip()}

## Secondary style options
{row.get("Secondary Styles","").strip()}

## Landing page pattern
{row.get("Landing Page Pattern","").strip()}

## Dashboard style (if applicable)
{row.get("Dashboard Style (if applicable)","").strip()}

## Color palette focus
{row.get("Color Palette Focus","").strip()}

## Key considerations
{row.get("Key Considerations","").strip()}

## Related
- [[{slug.replace('-','-')}]] (palette, if matching slug)
"""
    (PATTERNS/f"{slug}.md").write_text(body)
    upm_ok += 1

print(f"  upm enriched: {upm_ok}")
print(f"  upm miss: {len(upm_miss)}")
for m in upm_miss[:10]: print(f"    - {m}")

print(f"\n=== Summary ===")
print(f"Patterns enriched (designmd.ai): {p_ok}")
print(f"Patterns enriched (ui-ux-pro-max products.csv): {upm_ok}")
print(f"Components enriched: {c_ok}")
print(f"Failures: patterns={len(p_fail)}, components={len(c_fail)}, upm={len(upm_miss)}")
