#!/usr/bin/env python3
"""Merge whyashthakker/design-md-templates-skills into Skills/industries/."""
from pathlib import Path

BASE = Path("/Users/umair/Documents/Youmair/Skills research")
INDUSTRIES = BASE / "Skills" / "industries"
REPO = Path("/tmp/design-md-templates-skills/.agents/designs")
TODAY = "2026-05-13"

# My slug → repo slug. Most are <brand>-clone → <brand>.
CLONE_MAP = {
    "netflix-clone":"netflix","openai-clone":"openai","github-clone":"github","google-clone":"google",
    "medium-clone":"medium","twitch-clone":"twitch","dropbox-clone":"dropbox","microsoft-clone":"microsoft",
    "loom-clone":"loom","descript-clone":"descript","reddit-clone":"reddit","discord-clone":"discord",
    "cloudflare-clone":"cloudflare","flipkart-clone":"flipkart","byjus-clone":"byjus",
    "cashapp-clone":"cashapp","zomato-clone":"zomato","swiggy-clone":"swiggy","substack-clone":"substack",
    "airtel-clone":"airtel","jio-clone":"jio","paytm-clone":"paytm","phonepe-clone":"phonepe",
    "razorpay-clone":"razorpay","groww-clone":"groww","nykaa-clone":"nykaa","myntra-clone":"myntra",
    "ola-clone":"ola","robinhood-clone":"robinhood","bookmyshow-clone":"bookmyshow",
    "attio-clone":"attio","rive-clone":"rive","height-clone":"height","humane-clone":"humane",
    "bento-clone":"bento","duolingo-clone":"duolingo","ghost-clone":"ghost","kagi-clone":"kagi",
    "arc-clone":"arc","family-clone":"family","amie-clone":"amie","deepl-clone":"deepl",
    "cred-clone":"cred","reflect-clone":"reflect","tally-clone":"tally","rabbit-clone":"rabbit",
    "beehiiv-clone":"beehiiv","cron-clone":"cron","unacademy-clone":"unacademy","licious-clone":"licious",
    "bigbasket-clone":"bigbasket","tata1mg-clone":"tata1mg","policybazaar-clone":"policybazaar",
}

# Brands only in whyashthakker, not yet in my industries folder
EXTRA_BRANDS = {
    "explainx-ai-brand":"explainx.ai",
    "olly-social":"olly.social",
    "bgremover-video":"bgremover.video",
    "infloq-com":"infloq.com",
    "bgblur-com":"bgblur.com",
}

count_ok, count_skip, count_fail = 0, 0, 0

def process(target_slug, repo_slug):
    global count_ok, count_skip, count_fail
    src = REPO / repo_slug / "DESIGN.md"
    if not src.exists():
        count_fail += 1
        print(f"  ! missing {repo_slug}/DESIGN.md")
        return
    body = src.read_text()
    target = INDUSTRIES / f"{target_slug}.md"
    fm = f"""---
name: {target_slug}
type: brand-system / whyashthakker-collection
category: industries
platforms: [explainx-ai-registry]
source_repo: https://github.com/whyashthakker/design-md-templates-skills/tree/main/.agents/designs/{repo_slug}
fetched_at: {TODAY}
status: downloaded
---

"""
    target.write_text(fm + body)
    count_ok += 1
    print(f"  ✓ {target_slug:30s} ← {repo_slug:25s} ({len(body):>6,} bytes)")

print("=== Filling *-clone files ===")
for ts, rs in CLONE_MAP.items():
    process(ts, rs)

print()
print("=== Adding brands not yet stubbed ===")
for ts, rs in EXTRA_BRANDS.items():
    process(ts, rs)

print()
print(f"Filled: {count_ok}")
print(f"Failed: {count_fail}")
