---
name: design-research-discover
type: slash-command / design-research
category: commands
platforms: [marie-claire-dean-designer-skills]
invocation: /design-research:discover
source: https://github.com/Owl-Listener/designer-skills/blob/main/design-research/commands/discover.md
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# /design-research:discover

---
description: Run a full user research cycle — persona creation, empathy mapping, and journey mapping for a product or feature.
argument-hint: [product or feature to research]
---

Run a full user research discovery cycle by chaining these steps:

1. Use the `user-persona` skill to create 2-4 user personas from available research data
2. Use the `empathy-map` skill to build empathy maps for the primary persona
3. Use the `journey-map` skill to map the end-to-end user journey for the primary persona
4. Synthesize findings into a research summary with key insights and design implications
5. After completion, suggest: "Want me to `/interview` to prepare scripts for validating these personas?" or "Want me to `/test-plan` to design usability tests?"
