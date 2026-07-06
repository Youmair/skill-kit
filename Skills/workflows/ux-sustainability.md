---
name: ux-sustainability
type: ux-guideline
category: workflows
platforms: [ui-ux-pro-max-skill]
source: local ~/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv
license: MIT
url_sources:
  - https://github.com/AnaghaSarmalkar/ui-ux-pro-max
fetched_at: 2026-05-13
status: enriched
---

# UX Guidelines — Sustainability

2 rules in this category.

## Auto-Play Video — *Medium* *(platform: Web)*

Video consumes massive data and energy

**Do:** Click-to-play or pause when off-screen

**Don't:** Auto-play high-res video loops

**Good:**
```
playsInline muted preload='none'
```

**Bad:**
```
autoplay loop
```

## Asset Weight — *Medium* *(platform: Web)*

Heavy 3D/Image assets increase carbon footprint

**Do:** Compress and lazy load 3D models

**Don't:** Load 50MB textures

**Good:**
```
Draco compression
```

**Bad:**
```
Raw .obj files
```

