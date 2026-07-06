---
name: value-needs-onchange
type: audit-rule / hydration-safety
category: rules
platforms: [vercel-web-interface-guidelines]
match_score: 2/3
source: https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# Value Needs Onchange

**Category:** Hydration Safety

## Rule

- Inputs with `value` need `onChange` (or use `defaultValue` for uncontrolled)

## How to apply

This is one of 93 rules in the Vercel Web Interface Guidelines. Pair with [vercel-deploy](https://github.com/vercel-labs/agent-skills) for full code audits.
