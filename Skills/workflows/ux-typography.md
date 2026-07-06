---
name: ux-typography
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

# UX Guidelines — Typography

6 rules in this category.

## Line Height — *Medium* *(platform: All)*

Adequate line height improves readability

**Do:** Use 1.5-1.75 for body text

**Don't:** Cramped or excessive line height

**Good:**
```
leading-relaxed (1.625)
```

**Bad:**
```
leading-none (1)
```

## Line Length — *Medium* *(platform: Web)*

Long lines are hard to read

**Do:** Limit to 65-75 characters per line

**Don't:** Full-width text on large screens

**Good:**
```
max-w-prose
```

**Bad:**
```
Full viewport width text
```

## Font Size Scale — *Medium* *(platform: All)*

Consistent type hierarchy aids scanning

**Do:** Use consistent modular scale

**Don't:** Random font sizes

**Good:**
```
Type scale (12 14 16 18 24 32)
```

**Bad:**
```
Arbitrary sizes
```

## Font Loading — *Medium* *(platform: Web)*

Fonts should load without layout shift

**Do:** Reserve space with fallback font

**Don't:** Layout shift when fonts load

**Good:**
```
font-display: swap + similar fallback
```

**Bad:**
```
No fallback font
```

## Contrast Readability — *High* *(platform: All)*

Body text needs good contrast

**Do:** Use darker text on light backgrounds

**Don't:** Gray text on gray background

**Good:**
```
text-gray-900 on white
```

**Bad:**
```
text-gray-400 on gray-100
```

## Heading Clarity — *Medium* *(platform: All)*

Headings should stand out from body

**Do:** Clear size/weight difference

**Don't:** Headings similar to body text

**Good:**
```
Bold + larger size
```

**Bad:**
```
Same size as body
```

