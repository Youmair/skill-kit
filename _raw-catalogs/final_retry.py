#!/usr/bin/env python3
"""Final retry — 16 designmd.ai industries that hit final 429s."""
import urllib.request, urllib.error, time
from pathlib import Path

INDUSTRIES = Path("/Users/umair/Documents/Youmair/Skills research/Skills/industries")
TODAY = "2026-05-13"

RETRIES = {
    "brunopetrovic-aurora-gl":                    ("brunopetrovic","aurora-gl"),
    "brunopetrovic-cognitive-processing-hub":     ("brunopetrovic","cognitive-processing-hub"),
    "brunopetrovic-neurovox-neural-audio-engine": ("brunopetrovic","neurovox-neural-audio-engine"),
    "brunopetrovic-pulsegrid":                    ("brunopetrovic","pulsegrid"),
    "brunopetrovic-runway-clone":                 ("brunopetrovic","runway"),
    "brunopetrovic-warp-clone":                   ("brunopetrovic","warp"),
    "chef-brushstroke":         ("chef","brushstroke-design-system"),
    "chef-crypto-blue":         ("chef","crypto-blue"),
    "chef-debugdeck":           ("chef","debugdeck"),
    "chef-farmtable":           ("chef","farmtable"),
    "chef-flip7-2":             ("yiujc","flip7-2"),
    "chef-homenest":            ("chef","homenest"),
    "chef-ledgercraft":         ("chef","ledgercraft"),
    "chef-medicare":            ("chef","medicare"),
    "chef-midnight-banking-dashboard": ("nswamy14","midnight-banking-dashboard"),
    "chef-orange-forum":        ("chef","orange-forum"),
}

def fetch(user, slug, retries=3):
    url = f"https://designmd.ai/api/v1/kits/{user}/{slug}/download"
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 (knowledge-base fetcher)"})
    for i in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=15) as r: return r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code == 429 and i < retries-1:
                wait = 45 * (i+1); print(f"  [429 wait {wait}s]", flush=True); time.sleep(wait); continue
            return f"__HTTP_{e.code}__"
        except Exception as e:
            return f"__ERR__:{e}"
    return "__EXHAUSTED__"

print("Warmup 90s...", flush=True); time.sleep(90)

ok, fail = 0, []
for slug, (user, real) in RETRIES.items():
    body = fetch(user, real)
    if body.startswith("__"):
        print(f"  ! {slug}: {body[:30]}", flush=True); fail.append(slug); time.sleep(5); continue
    fm = f"""---
name: {slug}
type: brand-system / designmd-ai-community
category: industries
platforms: [designmd-ai]
source_url: https://designmd.ai/{user}/{real}
license: per-kit
fetched_at: {TODAY}
status: downloaded
---

"""
    (INDUSTRIES/f"{slug}.md").write_text(fm + body)
    print(f"  OK {slug:50s} ({len(body):,} bytes)", flush=True)
    ok += 1
    time.sleep(8)

print(f"\nResult: ok={ok}, fail={len(fail)}", flush=True)
