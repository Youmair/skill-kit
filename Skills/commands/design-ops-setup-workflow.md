---
name: design-ops-setup-workflow
type: slash-command / design-ops
category: commands
platforms: [marie-claire-dean-designer-skills]
invocation: /design-ops:setup-workflow
source: https://github.com/Owl-Listener/designer-skills/blob/main/design-ops/commands/setup-workflow.md
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# /design-ops:setup-workflow

---
description: Set up a design team workflow and rituals.
argument-hint: "[team size and context, e.g., '4-person design team in a startup' or 'design system team']"
---
# /setup-workflow
Set up a design team workflow.
## Steps
1. **Team structure** — Define roles and responsibilities using `team-workflow` skill.
2. **Rituals** — Establish collaboration cadence using `team-workflow` skill.
3. **Critique process** — Set up design critique format using `design-critique` skill.
4. **Review gates** — Define quality checkpoints using `design-review-process` skill.
5. **Versioning** — Establish file and library versioning using `version-control-strategy` skill.
6. **QA process** — Set up design QA workflow using `design-qa-checklist` skill.
## Output
Team workflow document with rituals calendar, critique format, review process, versioning strategy, QA checklist, and tooling recommendations.
Consider following up with `/plan-sprint` to kick off your first project with the new workflow.
