---
name: ux-feedback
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

# UX Guidelines — Feedback

6 rules in this category.

## Loading Indicators — *High* *(platform: All)*

Show system status during waits

**Do:** Show spinner/skeleton for operations > 300ms

**Don't:** No feedback during loading

**Good:**
```
Skeleton or spinner
```

**Bad:**
```
Frozen UI
```

## Empty States — *Medium* *(platform: All)*

Guide users when no content exists

**Do:** Show helpful message and action

**Don't:** Blank empty screens

**Good:**
```
No items yet. Create one!
```

**Bad:**
```
Empty white space
```

## Error Recovery — *Medium* *(platform: All)*

Help users recover from errors

**Do:** Provide clear next steps

**Don't:** Error without recovery path

**Good:**
```
Try again button + help link
```

**Bad:**
```
Error message only
```

## Progress Indicators — *Medium* *(platform: All)*

Show progress for multi-step processes

**Do:** Step indicators or progress bar

**Don't:** No indication of progress

**Good:**
```
Step 2 of 4 indicator
```

**Bad:**
```
No step information
```

## Toast Notifications — *Medium* *(platform: All)*

Transient messages for non-critical info

**Do:** Auto-dismiss after 3-5 seconds

**Don't:** Toasts that never disappear

**Good:**
```
Auto-dismiss toast
```

**Bad:**
```
Persistent toast
```

## Confirmation Messages — *Medium* *(platform: All)*

Confirm successful actions

**Do:** Brief success message

**Don't:** Silent success

**Good:**
```
Saved successfully toast
```

**Bad:**
```
No confirmation
```

