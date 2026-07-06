---
name: interaction-design-error-flow
type: slash-command / interaction-design
category: commands
platforms: [marie-claire-dean-designer-skills]
invocation: /interaction-design:error-flow
source: https://github.com/Owl-Listener/designer-skills/blob/main/interaction-design/commands/error-flow.md
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# /interaction-design:error-flow

---
description: Design a complete error handling flow for a feature.
argument-hint: "[feature name, e.g., 'payment processing' or 'file upload']"
---
# /error-flow
Design complete error handling for a feature.
## Steps
1. **Identify errors** — List all possible error conditions using `error-handling-ux` skill.
2. **Prevention** — Design prevention measures using `error-handling-ux` skill.
3. **State modeling** — Map error states using `state-machine` skill.
4. **Feedback** — Design error communication using `feedback-patterns` skill.
5. **Recovery** — Design recovery paths using `error-handling-ux` skill.
6. **Loading** — Handle timeout and retry states using `loading-states` skill.
## Output
Error handling specification with error inventory, prevention measures, state diagram, error messages, recovery flows, and retry strategies.
Consider following up with `/map-states` for the full component state model.
