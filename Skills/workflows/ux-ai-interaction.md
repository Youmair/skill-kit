---
name: ux-ai-interaction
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

# UX Guidelines — AI Interaction

3 rules in this category.

## Disclaimer — *High* *(platform: All)*

Users need to know they talk to AI

**Do:** Clearly label AI generated content

**Don't:** Present AI as human

**Good:**
```
AI Assistant label
```

**Bad:**
```
Fake human name without label
```

## Streaming — *Medium* *(platform: All)*

Waiting for full text is slow

**Do:** Stream text response token by token

**Don't:** Show loading spinner for 10s+

**Good:**
```
Typewriter effect
```

**Bad:**
```
Spinner until 100% complete
```

## Feedback Loop — *Low* *(platform: All)*

AI needs user feedback to improve

**Do:** Thumps up/down or 'Regenerate'

**Don't:** Static output only

**Good:**
```
Feedback component
```

**Bad:**
```
Read-only text
```

