---
name: ui-design-responsive-audit
type: slash-command / ui-design
category: commands
platforms: [marie-claire-dean-designer-skills]
invocation: /ui-design:responsive-audit
source: https://github.com/Owl-Listener/designer-skills/blob/main/ui-design/commands/responsive-audit.md
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# /ui-design:responsive-audit

---
description: Audit a design for responsive behavior across breakpoints.
argument-hint: "[screen or feature name to audit]"
---
# /responsive-audit
Audit a design for responsive behavior.
## Steps
1. **Breakpoints** — Review behavior at each breakpoint using `responsive-design` skill.
2. **Grid** — Check layout grid compliance using `layout-grid` skill.
3. **Typography** — Verify type scaling using `typography-scale` skill.
4. **Spacing** — Check spacing consistency using `spacing-system` skill.
5. **Hierarchy** — Verify hierarchy holds at all sizes using `visual-hierarchy` skill.
6. **Touch targets** — Verify minimum sizes for touch using `responsive-design` skill.
7. **Report** — Document findings with recommendations.
## Output
Responsive audit report with findings per breakpoint, compliance status, and remediation recommendations.
Consider following up with `/design-screen` to redesign problem areas.
