---
name: ux-forms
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

# UX Guidelines — Forms

10 rules in this category.

## Input Labels — *High* *(platform: All)*

Every input needs a visible label

**Do:** Always show label above or beside input

**Don't:** Placeholder as only label

**Good:**
```
<label>Email</label><input>
```

**Bad:**
```
placeholder='Email' only
```

## Error Placement — *Medium* *(platform: All)*

Errors should appear near the problem

**Do:** Show error below related input

**Don't:** Single error message at top of form

**Good:**
```
Error under each field
```

**Bad:**
```
All errors at form top
```

## Inline Validation — *Medium* *(platform: All)*

Validate as user types or on blur

**Do:** Validate on blur for most fields

**Don't:** Validate only on submit

**Good:**
```
onBlur validation
```

**Bad:**
```
Submit-only validation
```

## Input Types — *Medium* *(platform: All)*

Use appropriate input types

**Do:** Use email tel number url etc

**Don't:** Text input for everything

**Good:**
```
type='email'
```

**Bad:**
```
type='text' for email
```

## Autofill Support — *Medium* *(platform: Web)*

Help browsers autofill correctly

**Do:** Use autocomplete attribute properly

**Don't:** Block or ignore autofill

**Good:**
```
autocomplete='email'
```

**Bad:**
```
autocomplete='off' everywhere
```

## Required Indicators — *Medium* *(platform: All)*

Mark required fields clearly

**Do:** Use asterisk or (required) text

**Don't:** No indication of required fields

**Good:**
```
* required indicator
```

**Bad:**
```
Guess which are required
```

## Password Visibility — *Medium* *(platform: All)*

Let users see password while typing

**Do:** Toggle to show/hide password

**Don't:** No visibility toggle

**Good:**
```
Show/hide password button
```

**Bad:**
```
Password always hidden
```

## Submit Feedback — *High* *(platform: All)*

Confirm form submission status

**Do:** Show loading then success/error state

**Don't:** No feedback after submit

**Good:**
```
Loading -> Success message
```

**Bad:**
```
Button click with no response
```

## Input Affordance — *Medium* *(platform: All)*

Inputs should look interactive

**Do:** Use distinct input styling

**Don't:** Inputs that look like plain text

**Good:**
```
Border/background on inputs
```

**Bad:**
```
Borderless inputs
```

## Mobile Keyboards — *Medium* *(platform: Mobile)*

Show appropriate keyboard for input type

**Do:** Use inputmode attribute

**Don't:** Default keyboard for all inputs

**Good:**
```
inputmode='numeric'
```

**Bad:**
```
Text keyboard for numbers
```

