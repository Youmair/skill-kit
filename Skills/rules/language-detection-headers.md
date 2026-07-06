---
name: language-detection-headers
type: audit-rule / locale-i18n
category: rules
platforms: [vercel-web-interface-guidelines]
match_score: 1/3
source: https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# Language Detection Headers

**Category:** Locale & i18n

## Rule

- Detect language via `Accept-Language` / `navigator.languages`, not IP

## How to apply

This is one of 93 rules in the Vercel Web Interface Guidelines. Pair with [vercel-deploy](https://github.com/vercel-labs/agent-skills) for full code audits.
