---
name: ux-interaction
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

# UX Guidelines — Interaction

8 rules in this category.

## Focus States — *High* *(platform: All)*

Keyboard users need visible focus indicators

**Do:** Use visible focus rings on interactive elements

**Don't:** Remove focus outline without replacement

**Good:**
```
focus:ring-2 focus:ring-blue-500
```

**Bad:**
```
outline-none without alternative
```

## Hover States — *Medium* *(platform: Web)*

Visual feedback on interactive elements

**Do:** Change cursor and add subtle visual change

**Don't:** No hover feedback on clickable elements

**Good:**
```
hover:bg-gray-100 cursor-pointer
```

**Bad:**
```
No hover style
```

## Active States — *Medium* *(platform: All)*

Show immediate feedback on press/click

**Do:** Add pressed/active state visual change

**Don't:** No feedback during interaction

**Good:**
```
active:scale-95
```

**Bad:**
```
No active state
```

## Disabled States — *Medium* *(platform: All)*

Clearly indicate non-interactive elements

**Do:** Reduce opacity and change cursor

**Don't:** Confuse disabled with normal state

**Good:**
```
opacity-50 cursor-not-allowed
```

**Bad:**
```
Same style as enabled
```

## Loading Buttons — *High* *(platform: All)*

Prevent double submission during async actions

**Do:** Disable button and show loading state

**Don't:** Allow multiple clicks during processing

**Good:**
```
disabled={loading} spinner
```

**Bad:**
```
Button clickable while loading
```

## Error Feedback — *High* *(platform: All)*

Users need to know when something fails

**Do:** Show clear error messages near problem

**Don't:** Silent failures with no feedback

**Good:**
```
Red border + error message
```

**Bad:**
```
No indication of error
```

## Success Feedback — *Medium* *(platform: All)*

Confirm successful actions to users

**Do:** Show success message or visual change

**Don't:** No confirmation of completed action

**Good:**
```
Toast notification or checkmark
```

**Bad:**
```
Action completes silently
```

## Confirmation Dialogs — *High* *(platform: All)*

Prevent accidental destructive actions

**Do:** Confirm before delete/irreversible actions

**Don't:** Delete without confirmation

**Good:**
```
Are you sure modal
```

**Bad:**
```
Direct delete on click
```

