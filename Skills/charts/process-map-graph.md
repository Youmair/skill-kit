---
name: process-map-graph
type: chart-type
category: charts
platforms: [ui-ux-pro-max-skill]
source: local ~/.claude/skills/ui-ux-pro-max/data/charts.csv
license: MIT
url_sources:
  - https://github.com/AnaghaSarmalkar/ui-ux-pro-max
fetched_at: 2026-05-13
status: enriched
---

# Process Map / Graph

## Use this chart when

- **Data type:** Process Mining
- **Keywords / signals:** process, mining, variants, path, bottleneck, log

## Alternative chart types

Directed Acyclic Graph (DAG), Petri Net

## Color guidance
Happy path: #10B981 (Thick). Deviations: #F59E0B (Thin). Bottlenecks: #EF4444.

## Performance impact
⚠ Moderate to Heavy

## Accessibility notes
⚠ Complex graphs hard to navigate. Provide path summary.

## Library recommendation
React-Flow, Cytoscape.js, Recharts

## Interactivity level
Drag + Node-Click
