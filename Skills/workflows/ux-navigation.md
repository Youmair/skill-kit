---
name: ux-navigation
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

# UX Guidelines — Navigation

6 rules in this category.

## Smooth Scroll — *High* *(platform: Web)*

Anchor links should scroll smoothly to target section

**Do:** Use scroll-behavior: smooth on html element

**Don't:** Jump directly without transition

**Good:**
```
html { scroll-behavior: smooth; }
```

**Bad:**
```
<a href='#section'> without CSS
```

## Sticky Navigation — *Medium* *(platform: Web)*

Fixed nav should not obscure content

**Do:** Add padding-top to body equal to nav height

**Don't:** Let nav overlap first section content

**Good:**
```
pt-20 (if nav is h-20)
```

**Bad:**
```
No padding compensation
```

## Active State — *Medium* *(platform: All)*

Current page/section should be visually indicated

**Do:** Highlight active nav item with color/underline

**Don't:** No visual feedback on current location

**Good:**
```
text-primary border-b-2
```

**Bad:**
```
All links same style
```

## Back Button — *High* *(platform: Mobile)*

Users expect back to work predictably

**Do:** Preserve navigation history properly

**Don't:** Break browser/app back button behavior

**Good:**
```
history.pushState()
```

**Bad:**
```
location.replace()
```

## Deep Linking — *Medium* *(platform: All)*

URLs should reflect current state for sharing

**Do:** Update URL on state/view changes

**Don't:** Static URLs for dynamic content

**Good:**
```
Use query params or hash
```

**Bad:**
```
Single URL for all states
```

## Breadcrumbs — *Low* *(platform: Web)*

Show user location in site hierarchy

**Do:** Use for sites with 3+ levels of depth

**Don't:** Use for flat single-level sites

**Good:**
```
Home > Category > Product
```

**Bad:**
```
Only on deep nested pages
```

