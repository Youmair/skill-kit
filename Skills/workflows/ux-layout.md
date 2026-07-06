---
name: ux-layout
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

# UX Guidelines — Layout

7 rules in this category.

## Z-Index Management — *High* *(platform: Web)*

Stacking context conflicts cause hidden elements

**Do:** Define z-index scale system (10 20 30 50)

**Don't:** Use arbitrary large z-index values

**Good:**
```
z-10 z-20 z-50
```

**Bad:**
```
z-[9999]
```

## Overflow Hidden — *Medium* *(platform: Web)*

Hidden overflow can clip important content

**Do:** Test all content fits within containers

**Don't:** Blindly apply overflow-hidden

**Good:**
```
overflow-auto with scroll
```

**Bad:**
```
overflow-hidden truncating content
```

## Fixed Positioning — *Medium* *(platform: Web)*

Fixed elements can overlap or be inaccessible

**Do:** Account for safe areas and other fixed elements

**Don't:** Stack multiple fixed elements carelessly

**Good:**
```
Fixed nav + fixed bottom with gap
```

**Bad:**
```
Multiple overlapping fixed elements
```

## Stacking Context — *Medium* *(platform: Web)*

New stacking contexts reset z-index

**Do:** Understand what creates new stacking context

**Don't:** Expect z-index to work across contexts

**Good:**
```
Parent with z-index isolates children
```

**Bad:**
```
z-index: 9999 not working
```

## Content Jumping — *High* *(platform: Web)*

Layout shift when content loads is jarring

**Do:** Reserve space for async content

**Don't:** Let images/content push layout around

**Good:**
```
aspect-ratio or fixed height
```

**Bad:**
```
No dimensions on images
```

## Viewport Units — *Medium* *(platform: Web)*

100vh can be problematic on mobile browsers

**Do:** Use dvh or account for mobile browser chrome

**Don't:** Use 100vh for full-screen mobile layouts

**Good:**
```
min-h-dvh or min-h-screen
```

**Bad:**
```
h-screen on mobile
```

## Container Width — *Medium* *(platform: Web)*

Content too wide is hard to read

**Do:** Limit max-width for text content (65-75ch)

**Don't:** Let text span full viewport width

**Good:**
```
max-w-prose or max-w-3xl
```

**Bad:**
```
Full width paragraphs
```

