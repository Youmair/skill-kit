---
name: comparative-analysis-dashboard
type: ux-pattern / dashboard-or-landing-style
category: patterns
platforms: [ui-ux-pro-max-skill]
matched_csv_row: Comparative Analysis Dashboard
source: local ~/.claude/skills/ui-ux-pro-max/data/styles.csv
license: MIT
url_sources:
  - https://github.com/AnaghaSarmalkar/ui-ux-pro-max
fetched_at: 2026-05-13
status: enriched
---

# Comparative Analysis Dashboard

## Type / use case
BI/Analytics

## Keywords / signals
Side-by-side comparisons, period-over-period metrics, A/B test results, regional comparisons, performance benchmarks

## Primary colors
Comparison colors: primary (blue), comparison (orange/purple), delta indicator (green/red)

## Secondary colors
Winning metric color (green), losing metric color (red), neutral comparison (grey), benchmark colors

## Effects & animation
Comparison bar animations (grow to value), delta indicator animations (direction arrows), highlight on compare

## Best for
Period-over-period reporting, A/B test dashboards, market comparison, competitive analysis, regional performance

## Do not use for
Single metric dashboards, future projections (use forecasting), real-time only (no historical)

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
Design a comparison dashboard. Use: side-by-side metrics, period selectors (vs last month), delta indicators (+/-), benchmark lines, A/B comparison tables, winning/losing highlights, percentage change badges.

## CSS / technical keywords
display: flex for side-by-side, gap for comparison spacing, color coding (green up, red down), arrow indicators, diff highlighting, comparison table zebra striping

## Implementation checklist
☐ Period selector works, ☐ Deltas calculated, ☐ Colors meaningful, ☐ Benchmarks shown, ☐ Mobile stacks properly, ☐ Export comparison

## Design system variables
--positive-color: #22C55E, --negative-color: #EF4444, --neutral-color: #6B7280, --comparison-gap: 2rem, --arrow-size: 16px, --badge-padding: 4px 8px
