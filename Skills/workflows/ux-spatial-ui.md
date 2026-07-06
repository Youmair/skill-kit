---
name: ux-spatial-ui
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

# UX Guidelines — Spatial UI

2 rules in this category.

## Gaze Hover — *High* *(platform: VisionOS)*

Elements should respond to eye tracking before pinch

**Do:** Scale/highlight element on look

**Don't:** Static element until pinch

**Good:**
```
hoverEffect()
```

**Bad:**
```
onTap only
```

## Depth Layering — *Medium* *(platform: VisionOS)*

UI needs Z-depth to separate content from environment

**Do:** Use glass material and z-offset

**Don't:** Flat opaque panels blocking view

**Good:**
```
.glassBackgroundEffect()
```

**Bad:**
```
bg-white
```

