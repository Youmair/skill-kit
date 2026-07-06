---
name: ux-touch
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

# UX Guidelines — Touch

6 rules in this category.

## Touch Target Size — *High* *(platform: Mobile)*

Small buttons are hard to tap accurately

**Do:** Minimum 44x44px touch targets

**Don't:** Tiny clickable areas

**Good:**
```
min-h-[44px] min-w-[44px]
```

**Bad:**
```
w-6 h-6 buttons
```

## Touch Spacing — *Medium* *(platform: Mobile)*

Adjacent touch targets need adequate spacing

**Do:** Minimum 8px gap between touch targets

**Don't:** Tightly packed clickable elements

**Good:**
```
gap-2 between buttons
```

**Bad:**
```
gap-0 or gap-1
```

## Gesture Conflicts — *Medium* *(platform: Mobile)*

Custom gestures can conflict with system

**Do:** Avoid horizontal swipe on main content

**Don't:** Override system gestures

**Good:**
```
Vertical scroll primary
```

**Bad:**
```
Horizontal swipe carousel only
```

## Tap Delay — *Medium* *(platform: Mobile)*

300ms tap delay feels laggy

**Do:** Use touch-action CSS or fastclick

**Don't:** Default mobile tap handling

**Good:**
```
touch-action: manipulation
```

**Bad:**
```
No touch optimization
```

## Pull to Refresh — *Low* *(platform: Mobile)*

Accidental refresh is frustrating

**Do:** Disable where not needed

**Don't:** Enable by default everywhere

**Good:**
```
overscroll-behavior: contain
```

**Bad:**
```
Default overscroll
```

## Haptic Feedback — *Low* *(platform: Mobile)*

Tactile feedback improves interaction feel

**Do:** Use for confirmations and important actions

**Don't:** Overuse vibration feedback

**Good:**
```
navigator.vibrate(10)
```

**Bad:**
```
Vibrate on every tap
```

