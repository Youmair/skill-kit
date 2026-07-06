---
name: disable-spellcheck-sensitive
type: audit-rule / forms
category: rules
platforms: [vercel-web-interface-guidelines]
match_score: 2/3
source: https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# Disable Spellcheck Sensitive

**Category:** Forms

## Rule

- Disable spellcheck on emails, codes, usernames (`spellCheck={false}`)

## How to apply

This is one of 93 rules in the Vercel Web Interface Guidelines. Pair with [vercel-deploy](https://github.com/vercel-labs/agent-skills) for full code audits.
