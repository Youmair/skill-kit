---
name: design-research-interview
type: slash-command / design-research
category: commands
platforms: [marie-claire-dean-designer-skills]
invocation: /design-research:interview
source: https://github.com/Owl-Listener/designer-skills/blob/main/design-research/commands/interview.md
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# /design-research:interview

---
description: Prepare an interview script or summarize an interview transcript into structured insights.
argument-hint: [research goals for script, OR paste/attach transcript to summarize]
---

Prepare for or synthesize user interviews:

- If the user wants to **prepare**: Use the `interview-script` skill to create a structured interview script with warm-up, core exploration, and wrap-up sections.
- If the user provides a **transcript**: Use the `summarize-interview` skill to extract themes, quotes, pain points, and action items.
- After completion, suggest: "Want me to `/synthesize` to build an affinity diagram from multiple interviews?" or "Want me to `/discover` to create personas from these findings?"
