---
name: ux-content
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

# UX Guidelines — Content

4 rules in this category.

## Truncation — *Medium* *(platform: All)*

Handle long content gracefully

**Do:** Truncate with ellipsis and expand option

**Don't:** Overflow or broken layout

**Good:**
```
line-clamp-2 with expand
```

**Bad:**
```
Overflow or cut off
```

## Date Formatting — *Low* *(platform: All)*

Use locale-appropriate date formats

**Do:** Use relative or locale-aware dates

**Don't:** Ambiguous date formats

**Good:**
```
2 hours ago or locale format
```

**Bad:**
```
01/02/03
```

## Number Formatting — *Low* *(platform: All)*

Format large numbers for readability

**Do:** Use thousand separators or abbreviations

**Don't:** Long unformatted numbers

**Good:**
```
1.2K or 1,234
```

**Bad:**
```
1234567
```

## Placeholder Content — *Low* *(platform: All)*

Show realistic placeholders during dev

**Do:** Use realistic sample data

**Don't:** Lorem ipsum everywhere

**Good:**
```
Real sample content
```

**Bad:**
```
Lorem ipsum
```

