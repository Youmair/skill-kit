---
name: design-ops-handoff
type: slash-command / design-ops
category: commands
platforms: [marie-claire-dean-designer-skills]
invocation: /design-ops:handoff
source: https://github.com/Owl-Listener/designer-skills/blob/main/design-ops/commands/handoff.md
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# /design-ops:handoff

---
description: Generate a developer handoff package for a design.
argument-hint: "[screen, feature, or component to hand off]"
---
# /handoff
Generate a developer handoff package.
## Steps
1. **Visual specs** — Document all measurements and tokens using `handoff-spec` skill.
2. **Interaction specs** — Define states and behaviors using `handoff-spec` skill.
3. **QA criteria** — Create implementation checklist using `design-qa-checklist` skill.
4. **Review readiness** — Verify against review criteria using `design-review-process` skill.
5. **Version** — Tag the design version being handed off using `version-control-strategy` skill.
6. **Package** — Compile all specs, assets, and notes.
## Output
Complete handoff package with visual specs, interaction specs, asset list, QA checklist, and implementation notes.
Consider following up with `/setup-workflow` to establish the ongoing QA process.
