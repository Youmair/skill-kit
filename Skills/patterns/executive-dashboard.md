---
name: executive-dashboard
type: ux-pattern / dashboard-or-landing-style
category: patterns
platforms: [ui-ux-pro-max-skill]
matched_csv_row: Executive Dashboard
source: local ~/.claude/skills/ui-ux-pro-max/data/styles.csv
license: MIT
url_sources:
  - https://github.com/AnaghaSarmalkar/ui-ux-pro-max
fetched_at: 2026-05-13
status: enriched
---

# Executive Dashboard

## Type / use case
BI/Analytics

## Keywords / signals
High-level KPIs, large key metrics, minimal detail, summary view, trend indicators, at-a-glance insights, executive summary

## Primary colors
Brand colors, professional palette (blue/grey/white), accent for KPIs, red for alerts/concerns

## Secondary colors
KPI highlight colors: positive (green), negative (red), neutral (grey), trend arrow colors

## Effects & animation
KPI value animations (count-up), trend arrow direction animations, metric card hover lift, alert pulse effect

## Best for
C-suite dashboards, business summary reports, decision-maker dashboards, strategic planning views

## Do not use for
Detailed analyst dashboards, technical deep-dives, operational monitoring

## Light / Dark mode
- Light: ✓ Full
- Dark:  ✓ Full

## Performance / Accessibility / Mobile
- Performance: ⚡ Excellent
- Accessibility: ✓ WCAG AA
- Mobile-friendly: ✗ Low (not mobile-optimized)
- Conversion-focused: ✗ Not applicable

## Framework compatibility
Recharts 9/10, Chart.js 9/10, D3.js 10/10

## Era / Origin / Complexity
- Era: 2020s Modern
- Complexity: Medium

## AI prompt keywords
Design an executive dashboard. Use: large KPI cards (4-6 max), trend sparklines, high-level summary only, clean layout with white space, traffic light indicators (red/yellow/green), at-a-glance insights, minimal detail.

## CSS / technical keywords
display: flex for KPI row, large font-size (24-48px) for metrics, sparkline SVG inline, status indicators (border-left color), card shadows for hierarchy, responsive breakpoints

## Implementation checklist
☐ KPIs 4-6 maximum, ☐ Trends visible, ☐ Status colors clear, ☐ One-page view, ☐ Mobile simplified, ☐ Print-friendly layout

## Design system variables
--kpi-font-size: 48px, --sparkline-height: 32px, --status-green: #22C55E, --status-yellow: #F59E0B, --status-red: #EF4444, --card-min-width: 280px
