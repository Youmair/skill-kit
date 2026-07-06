---
name: virtualize-large-lists
type: audit-rule / performance
category: rules
platforms: [vercel-web-interface-guidelines]
match_score: 3/3
source: https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# Virtualize Large Lists

**Category:** Performance

## Rule

- Large lists (>50 items): virtualize (`virtua`, `content-visibility: auto`)

## How to apply

This is one of 93 rules in the Vercel Web Interface Guidelines. Pair with [vercel-deploy](https://github.com/vercel-labs/agent-skills) for full code audits.
