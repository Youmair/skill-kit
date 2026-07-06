---
name: deep-link-stateful-ui
type: audit-rule / navigation-state
category: rules
platforms: [vercel-web-interface-guidelines]
match_score: 3/3
source: https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# Deep Link Stateful Ui

**Category:** Navigation & State

## Rule

- Deep-link all stateful UI (if uses `useState`, consider URL sync via nuqs or similar)

## How to apply

This is one of 93 rules in the Vercel Web Interface Guidelines. Pair with [vercel-deploy](https://github.com/vercel-labs/agent-skills) for full code audits.
