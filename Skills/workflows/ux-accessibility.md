---
name: ux-accessibility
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

# UX Guidelines — Accessibility

11 rules in this category.

## Color Contrast — *High* *(platform: All)*

Text must be readable against background

**Do:** Minimum 4.5:1 ratio for normal text

**Don't:** Low contrast text

**Good:**
```
#333 on white (7:1)
```

**Bad:**
```
#999 on white (2.8:1)
```

## Color Only — *High* *(platform: All)*

Don't convey information by color alone

**Do:** Use icons/text in addition to color

**Don't:** Red/green only for error/success

**Good:**
```
Red text + error icon
```

**Bad:**
```
Red border only for error
```

## Alt Text — *High* *(platform: All)*

Images need text alternatives

**Do:** Descriptive alt text for meaningful images

**Don't:** Empty or missing alt attributes

**Good:**
```
alt='Dog playing in park'
```

**Bad:**
```
alt='' for content images
```

## Heading Hierarchy — *Medium* *(platform: Web)*

Screen readers use headings for navigation

**Do:** Use sequential heading levels h1-h6

**Don't:** Skip heading levels or misuse for styling

**Good:**
```
h1 then h2 then h3
```

**Bad:**
```
h1 then h4
```

## ARIA Labels — *High* *(platform: All)*

Interactive elements need accessible names

**Do:** Add aria-label for icon-only buttons

**Don't:** Icon buttons without labels

**Good:**
```
aria-label='Close menu'
```

**Bad:**
```
<button><Icon/></button>
```

## Keyboard Navigation — *High* *(platform: Web)*

All functionality accessible via keyboard

**Do:** Tab order matches visual order

**Don't:** Keyboard traps or illogical tab order

**Good:**
```
tabIndex for custom order
```

**Bad:**
```
Unreachable elements
```

## Screen Reader — *Medium* *(platform: All)*

Content should make sense when read aloud

**Do:** Use semantic HTML and ARIA properly

**Don't:** Div soup with no semantics

**Good:**
```
<nav> <main> <article>
```

**Bad:**
```
<div> for everything
```

## Form Labels — *High* *(platform: All)*

Inputs must have associated labels

**Do:** Use label with for attribute or wrap input

**Don't:** Placeholder-only inputs

**Good:**
```
<label for='email'>
```

**Bad:**
```
placeholder='Email' only
```

## Error Messages — *High* *(platform: All)*

Error messages must be announced

**Do:** Use aria-live or role=alert for errors

**Don't:** Visual-only error indication

**Good:**
```
role='alert'
```

**Bad:**
```
Red border only
```

## Skip Links — *Medium* *(platform: Web)*

Allow keyboard users to skip navigation

**Do:** Provide skip to main content link

**Don't:** No skip link on nav-heavy pages

**Good:**
```
Skip to main content link
```

**Bad:**
```
100 tabs to reach content
```

## Motion Sensitivity — *High* *(platform: All)*

Parallax/Scroll-jacking causes nausea

**Do:** Respect prefers-reduced-motion

**Don't:** Force scroll effects

**Good:**
```
@media (prefers-reduced-motion)
```

**Bad:**
```
ScrollTrigger.create()
```

