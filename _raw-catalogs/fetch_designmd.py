#!/usr/bin/env python3
"""Fetch designmd.ai community DESIGN.md files into Skills/industries/.
The download endpoint /api/v1/kits/<user>/<slug>/download returns text/markdown.
"""
from pathlib import Path
import urllib.request
import urllib.error
import time
import sys

BASE = Path("/Users/umair/Documents/Youmair/Skills research")
INDUSTRIES = BASE / "Skills" / "industries"
TODAY = "2026-05-13"

# Slug → (user, designmd_slug) — built from agent G's enumerated list of 283 entries.
# Filename slug in Skills/industries/ → (designmd-ai user, designmd-ai slug)
DESIGNMD_MAP = {
    # designmd.ai brand clones / industry systems (file-slug → (user, real-slug))
    "chef-genesis": ("chef", "genesis"),
    "chef-flip7-card-game": ("yiujc", "flip7-card-game"),
    "verdana-health": ("chef", "verdana-health-design-system"),
    "voicebox": ("chef", "voicebox"),
    "wattvision": ("groquispe100inf-max", "design-md-sistema-de-monitoreo-el-ctrico-wattvision"),
    "longcipher": ("Akagi201", "longcipher-design"),
    "ks-tools-france": ("xantilon", "ks-tools-france"),
    "35mm-talent-makers": ("juanBL", "35mm-talent-makers"),
    "solutions-treatment-center": ("TySnyder", "design-system-inspired-by-solutions-treatment-center"),
    "ifraldas": ("nogueirajf", "ifraldas-design-system"),
    "softro-saas": ("mangisaus", "softro-saas"),
    "heyalpha-kiosk": ("mahimaalphadroid015-eng", "heyalpha-ai-kiosk-design-system-v1-2"),
    "wolfsi": ("WOLFSI-DEVELOPMENT", "design-system"),
    "bitkub-admin": ("chai-wanchai", "wallet-tool-bitkub-admin"),
    "padel-championship": ("wlabidi91", "padel-championship-neon-athletic-dark"),
    "codecraft-academy": ("Zhandosik22", "codecraft-academy"),
    "al-razi-hub": ("sofiene-ghandri", "al-razi-hub-design-system"),
    "design-system-luxury-brand": ("Jmtamayocruz", "design-system-luxury-brand"),
    "event-proposal-deck": ("kimtim0923-hub", "event-proposal-deck"),
    "universidad-panamericana": ("matuspambol", "design-system-universidad-panamericana"),
    "carpro": ("ontugoshal2025v1-alt", "carpro-design-system"),
    "carpro-mobile": ("ontugoshal", "carpro-mobile-ui-design-system"),
    "memorial-financeiro-ibmm": ("tivitalinoplix-prog", "memorial-financeiro-ibmm-v5-0-2"),
    "karya": ("NEWbieerror", "karya-design-system"),
    "fixflow-odoo": ("ragabshiha", "fixflow-odoo-19-kit"),
    "software-requirements-srs": ("eldaphi05-pixel", "software-requirements-specification-srs"),
    "cooking-app-design": ("hoangndmiraisoft-hash", "cooking-app-design-system"),
    "designmd-ai-darkgreen": ("AtulPahal", "designmd-ai-darkgreen"),
}

# Chef-prefixed (user=chef, slug = rest after "chef-")
CHEF_SLUGS = [
    "red-broadcast","shopvibe","rawblock","ember-studio","green-deck","nomadkit","octo-code",
    "violet-issue","studioblank","crypto-blue","localguide","corpscale","open-serif","learnflow",
    "marketnest","resortlux","studioblank-design-system","purple-stream","bouncebox","prismatic-pay",
    "devlog","creative-crimson","coinpulse","cloud-tower","kidlearn","typegallery-design-system",
    "nordic-yellow","fooddash","trust-blue-pay","esportsarena","homenest","coral-stay","urbanloft",
    "wandermap","greenleaf","luxcart","budgetzen","terminalui-design-system","auction-quad",
    "swoosh-bold","propertyvue","cafeblend","doodlepad","hrflow","broadsheet","govkit","pulsepoint",
    "magspread","pixeldiary","zengrid","noirluxe","debugdeck","rentease","greenearth","healhub",
    "dark-ride","gitboard","creatorhub","electric-volt","createspace-design-system",
    "archline-design-system","schemablue","vaultline","gbrosss","campuskit","codecademy","podwave",
    "blue-pulse","bistromenu","marblecrest","prestige-purple","paystream","ledgercraft",
    "red-cinema","lime-commerce","spark-mart","quizforge","streamflix","complianceone",
    "mountain-view-bright","bullseye-red","newsdesk-red","supplygrid","midnightops","causeconnect",
    "owl-green","blurple-guild","emerald-base","gray-paper","wellpath","pharmflow","orange-cart",
    "apivault","farmtable","serif-journal","pastel-transfer","mono-deploy","navy-professional",
    "velvetedge","volunteerhub","green-trade","cupertino-minimal","channel-palette","gradient-story",
    "insureshield","recipebook","blue-grid","stream-green","neon-scroll","quickmart","pink-shot",
    "inkwell","cartcraft","indiecraft","orange-forum","blue-vault","clearview","social-blue",
    "pin-rouge","tutorspace",
    # additional chef entries that I prefixed differently
    "questui","thoughtstream","createspace","feedloop","touchflow","pipelinepro","micropost",
    "threadweave","storysnap","swipecard","block-canvas","design-multiplay","teamsync","team-blue",
    "insightdeck","starchart","metric-flow","minidash","maptrack","cloudpulse","adminforge",
    "bookingflow","docuforge","notipulse","chatbubble","green-chat","pureform","dropzone",
    "motionkit",
    # patterns/components I categorized elsewhere — keep map only for industries
]
for s in CHEF_SLUGS:
    # Most chef entries are in industries/ with the "chef-" prefix
    DESIGNMD_MAP[f"chef-{s}"] = ("chef", s)

# brunopetrovic entries
BP_SLUGS = [
    "aether-the-new-frontier","neural-synthesis","nx9-neural-gateway","freelance-designer-growth-partner",
    "advancedture","vertex-2","webgl-scene-editor-skeuomorphic-2d","atmospheric-glass","nexusech",
    "lumina","design-documentation-production","security-diagnostics","tactile-analytics-interface",
    "nexusgrid","aetherics","pulsegrid","aiface","axiom","aura-connect-interface","aurelia-systems-grid",
    "autonomous-infrastructure-command","protocol-interface","operative-selection","vertex-platform",
    "nexuture","nexus-v3","meridian-geo","platform-overview","systems-interface",
    "neurovox-neural-audio-engine","autonomous-traffic-vectors","paws-paths","quantumetry","vertexable",
    "nexlayer","globation","aurora-gl","nexum","blackbox-ai","morph","nexus-globa","quantum-network",
    "whitex","nexus-vision-logic","quantum-data-synchronization","quantum-systems",
    "nexus-orchestration-engine","vertex-digital-infrastructure","aura-platform",
    "aegisnode-global-kinetic-network","auracore-spatial-visualization-system","atmospheric-command-nexus",
    "synapse-enterprise-intelligence","nexural","system-focus-override-remix","extracta-system-terminal",
    "network-reboot","omnicore-quantum-mesh","nexus-core-autonomous-systems","quantum-architecture-features",
    "cognitive-processing-hub","nexus-analytics-dashboard","syntagma-cinematic-data-extraction",
    "diagnostic-architecture-model-teardown","financial-saas-platform-metrics","system-telemetry",
    "enterprize","choose-your-reality","nexus-core-2","velocity-infrastructure-for-scale",
    "nexis-compute-enterprise-ai-infrastructure","temporal-resonance-array",
    "legal-sys-automated-compliance-interface",
    # brand-clones already in main map with brand-name slug
]
for s in BP_SLUGS:
    DESIGNMD_MAP[f"brunopetrovic-{s}"] = ("brunopetrovic", s)

# brunopetrovic brand clones — slug overlaps with VoltAgent names
BP_BRAND_CLONES = {
    "shopify-clone": ("brunopetrovic", "shopify"),
    "supabase-clone": ("brunopetrovic", "supabase"),
    "notion-clone": ("brunopetrovic", "notion"),
    "playstation-clone": ("brunopetrovic", "playstation"),
    "wise-clone": ("brunopetrovic", "wise"),
    "raycast-clone": ("brunopetrovic", "raycast"),
    "vodafone-clone": ("brunopetrovic", "vodafone"),
    "uber-clone": ("brunopetrovic", "uber"),
    "spacex-clone": ("brunopetrovic", "spacex"),
    "revolut-clone": ("brunopetrovic", "revolut"),
    "warp-clone": ("brunopetrovic", "warp"),
    "ferrari-clone": ("brunopetrovic", "ferrari"),
    "bmw-m-clone": ("brunopetrovic", "bmw-m"),
    "lamborghini-clone": ("brunopetrovic", "lamborghini"),
    "renault-clone": ("brunopetrovic", "renault"),
    "nvidia-clone": ("brunopetrovic", "nvidia"),
    "mintlify-clone": ("brunopetrovic", "mintlify"),
    "opencode-clone": ("brunopetrovic", "opencode"),
    "runway-clone": ("brunopetrovic", "runway"),
    "binance-clone": ("brunopetrovic", "binance"),
    "apple-clone": ("brunopetrovic", "apple"),
}
DESIGNMD_MAP.update(BP_BRAND_CLONES)

def fetch(user, slug, max_retries=3):
    url = f"https://designmd.ai/api/v1/kits/{user}/{slug}/download"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (knowledge-base fetcher)"})
    for attempt in range(max_retries):
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                return r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < max_retries - 1:
                wait = 30 * (attempt + 1)
                print(f"        [429 — waiting {wait}s before retry {attempt+1}]", flush=True)
                time.sleep(wait)
                continue
            return f"__HTTP_ERROR__:{e.code}"
        except Exception as e:
            return f"__ERROR__:{e}"
    return "__HTTP_ERROR__:exhausted"

count_ok, count_skip, count_fail = 0, 0, 0
failures = []

# Filter to industry files that map to designmd.ai
files_to_fetch = []
for fn, (user, slug) in DESIGNMD_MAP.items():
    target = INDUSTRIES / f"{fn}.md"
    if not target.exists():
        continue
    existing = target.read_text()
    if "status: downloaded" in existing and "designmd.ai" in existing[:500]:
        count_skip += 1
        continue
    files_to_fetch.append((fn, user, slug, target))

print(f"Will fetch {len(files_to_fetch)} files from designmd.ai (skipped {count_skip} already-downloaded).")
print(f"Warmup: sleeping 60s to let rate-limit window reset before starting...")
time.sleep(60)
print()

for i, (fn, user, slug, target) in enumerate(files_to_fetch, 1):
    body = fetch(user, slug)
    if body.startswith("__"):
        count_fail += 1
        failures.append((fn, user, slug, body))
        print(f"  [{i:3d}/{len(files_to_fetch)}] FAIL  {fn:50s}  ({body[:40]})")
        time.sleep(0.3)
        continue
    # Compose new content
    new_content = f"""---
name: {fn}
type: brand-system / designmd-ai-community
category: industries
platforms: [designmd-ai]
source_url: https://designmd.ai/{user}/{slug}
download_endpoint: https://designmd.ai/api/v1/kits/{user}/{slug}/download
license: per-kit (MIT/CC0/CC-BY/CC-BY-SA)
fetched_at: {TODAY}
status: downloaded
---

{body}"""
    target.write_text(new_content)
    count_ok += 1
    print(f"  [{i:3d}/{len(files_to_fetch)}] OK    {fn:50s}  ({len(body):>6,} bytes)")
    time.sleep(5.0)   # Be polite to designmd.ai (avoid 429)

print()
print(f"Downloaded: {count_ok}")
print(f"Skipped:    {count_skip}")
print(f"Failed:     {count_fail}")
if failures:
    print("\nFailures (likely slug mismatch — manual mapping needed):")
    for fn, u, s, err in failures:
        print(f"  {fn}  → /{u}/{s}  → {err[:60]}")
