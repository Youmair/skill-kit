---
name: ux-animation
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

# UX Guidelines — Animation

8 rules in this category.

## Excessive Motion — *High* *(platform: All)*

Too many animations cause distraction and motion sickness

**Do:** Animate 1-2 key elements per view maximum

**Don't:** Animate everything that moves

**Good:**
```
Single hero animation
```

**Bad:**
```
animate-bounce on 5+ elements
```

## Duration Timing — *Medium* *(platform: All)*

Animations should feel responsive not sluggish

**Do:** Use 150-300ms for micro-interactions

**Don't:** Use animations longer than 500ms for UI

**Good:**
```
transition-all duration-200
```

**Bad:**
```
duration-1000
```

## Reduced Motion — *High* *(platform: All)*

Respect user's motion preferences

**Do:** Check prefers-reduced-motion media query

**Don't:** Ignore accessibility motion settings

**Good:**
```
@media (prefers-reduced-motion: reduce)
```

**Bad:**
```
No motion query check
```

## Loading States — *High* *(platform: All)*

Show feedback during async operations

**Do:** Use skeleton screens or spinners

**Don't:** Leave UI frozen with no feedback

**Good:**
```
animate-pulse skeleton
```

**Bad:**
```
Blank screen while loading
```

## Hover vs Tap — *High* *(platform: All)*

Hover effects don't work on touch devices

**Do:** Use click/tap for primary interactions

**Don't:** Rely only on hover for important actions

**Good:**
```
onClick handler
```

**Bad:**
```
onMouseEnter only
```

## Continuous Animation — *Medium* *(platform: All)*

Infinite animations are distracting

**Do:** Use for loading indicators only

**Don't:** Use for decorative elements

**Good:**
```
animate-spin on loader
```

**Bad:**
```
animate-bounce on icons
```

## Transform Performance — *Medium* *(platform: Web)*

Some CSS properties trigger expensive repaints

**Do:** Use transform and opacity for animations

**Don't:** Animate width/height/top/left properties

**Good:**
```
transform: translateY()
```

**Bad:**
```
top: 10px animation
```

## Easing Functions — *Low* *(platform: All)*

Linear motion feels robotic

**Do:** Use ease-out for entering ease-in for exiting

**Don't:** Use linear for UI transitions

**Good:**
```
ease-out
```

**Bad:**
```
linear
```

