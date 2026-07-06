---
name: ux-responsive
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

# UX Guidelines — Responsive

8 rules in this category.

## Mobile First — *Medium* *(platform: Web)*

Design for mobile then enhance for larger

**Do:** Start with mobile styles then add breakpoints

**Don't:** Desktop-first causing mobile issues

**Good:**
```
Default mobile + md: lg: xl:
```

**Bad:**
```
Desktop default + max-width queries
```

## Breakpoint Testing — *Medium* *(platform: Web)*

Test at all common screen sizes

**Do:** Test at 320 375 414 768 1024 1440

**Don't:** Only test on your device

**Good:**
```
Multiple device testing
```

**Bad:**
```
Single device development
```

## Touch Friendly — *High* *(platform: Web)*

Mobile layouts need touch-sized targets

**Do:** Increase touch targets on mobile

**Don't:** Same tiny buttons on mobile

**Good:**
```
Larger buttons on mobile
```

**Bad:**
```
Desktop-sized targets on mobile
```

## Readable Font Size — *High* *(platform: All)*

Text must be readable on all devices

**Do:** Minimum 16px body text on mobile

**Don't:** Tiny text on mobile

**Good:**
```
text-base or larger
```

**Bad:**
```
text-xs for body text
```

## Viewport Meta — *High* *(platform: Web)*

Set viewport for mobile devices

**Do:** Use width=device-width initial-scale=1

**Don't:** Missing or incorrect viewport

**Good:**
```
<meta name='viewport'...>
```

**Bad:**
```
No viewport meta tag
```

## Horizontal Scroll — *High* *(platform: Web)*

Avoid horizontal scrolling

**Do:** Ensure content fits viewport width

**Don't:** Content wider than viewport

**Good:**
```
max-w-full overflow-x-hidden
```

**Bad:**
```
Horizontal scrollbar on mobile
```

## Image Scaling — *Medium* *(platform: Web)*

Images should scale with container

**Do:** Use max-width: 100% on images

**Don't:** Fixed width images overflow

**Good:**
```
max-w-full h-auto
```

**Bad:**
```
width='800' fixed
```

## Table Handling — *Medium* *(platform: Web)*

Tables can overflow on mobile

**Do:** Use horizontal scroll or card layout

**Don't:** Wide tables breaking layout

**Good:**
```
overflow-x-auto wrapper
```

**Bad:**
```
Table overflows viewport
```

