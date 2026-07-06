---
name: data-dense-dashboard
type: ux-pattern / dashboard-or-landing-style
category: patterns
platforms: [ui-ux-pro-max-skill]
matched_csv_row: Data-Dense Dashboard
source: local ~/.claude/skills/ui-ux-pro-max/data/styles.csv
license: MIT
url_sources:
  - https://github.com/AnaghaSarmalkar/ui-ux-pro-max
fetched_at: 2026-05-13
status: enriched
---

# Data-Dense Dashboard

## Type / use case
BI/Analytics

## Keywords / signals
Multiple charts/widgets, data tables, KPI cards, minimal padding, grid layout, space-efficient, maximum data visibility

## Primary colors
Neutral primary (light grey/white #F5F5F5), data colors (blue/green/red), dark text #333333

## Secondary colors
Chart colors: success (green #22C55E), warning (amber #F59E0B), alert (red #EF4444), neutral (grey)

## Effects & animation
Hover tooltips, chart zoom on click, row highlighting on hover, smooth filter animations, data loading spinners

## Best for
Business intelligence dashboards, financial analytics, enterprise reporting, operational dashboards, data warehousing

## Do not use for
Marketing dashboards, consumer-facing analytics, simple reporting

## Light / Dark mode
- Light: ✓ Full
- Dark:  ✓ Full

## Performance / Accessibility / Mobile
- Performance: ⚡ Excellent
- Accessibility: ✓ WCAG AA
- Mobile-friendly: ◐ Medium
- Conversion-focused: ✗ Not applicable

## Framework compatibility
Recharts 9/10, Chart.js 9/10, D3.js 10/10

## Era / Origin / Complexity
- Era: 2020s Modern
- Complexity: Medium

## AI prompt keywords
Design a data-dense dashboard. Use: multiple chart widgets, KPI cards row, data tables with sorting, minimal padding (8-12px), efficient grid layout, filter sidebar, dense but readable typography, maximum information density.

## CSS / technical keywords
display: grid, grid-template-columns: repeat(12, 1fr), gap: 8px, padding: 12px, font-size: 12-14px, overflow: auto for tables, compact card design, sticky headers

## Implementation checklist
☐ Grid layout 12 columns, ☐ KPI cards responsive, ☐ Tables sortable, ☐ Filters functional, ☐ Loading states for data, ☐ Export functionality

## Design system variables
--grid-gap: 8px, --card-padding: 12px, --font-size-small: 12px, --table-row-height: 36px, --sidebar-width: 240px, --header-height: 56px
