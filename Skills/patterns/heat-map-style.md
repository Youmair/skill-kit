---
name: heat-map-style
type: ux-pattern / dashboard-or-landing-style
category: patterns
platforms: [ui-ux-pro-max-skill]
matched_csv_row: Heat Map & Heatmap Style
source: local ~/.claude/skills/ui-ux-pro-max/data/styles.csv
license: MIT
url_sources:
  - https://github.com/AnaghaSarmalkar/ui-ux-pro-max
fetched_at: 2026-05-13
status: enriched
---

# Heat Map & Heatmap Style

## Type / use case
BI/Analytics

## Keywords / signals
Color-coded grid/matrix, data intensity visualization, geographical heat maps, correlation matrices, cell-based representation, gradient coloring

## Primary colors
Gradient scale: Cool (blue #0080FF) to hot (red #FF0000), neutral middle (white/yellow)

## Secondary colors
Support gradients: Light (cool blue) to dark (warm red), divergent for positive/negative data, monochromatic options

## Effects & animation
Color gradient transitions on data change, cell highlighting on hover, tooltip reveal on click, smooth color animation

## Best for
Geographical analysis, performance matrices, correlation analysis, user behavior heatmaps, temperature/intensity data

## Do not use for
Linear data representation, categorical comparisons (use bar charts), small datasets

## Light / Dark mode
- Light: ✓ Full
- Dark:  ✓ Full (with adjustments)

## Performance / Accessibility / Mobile
- Performance: ⚡ Excellent
- Accessibility: ⚠ Colorblind considerations
- Mobile-friendly: ◐ Medium
- Conversion-focused: ✗ Not applicable

## Framework compatibility
Recharts 9/10, Chart.js 9/10, D3.js 10/10

## Era / Origin / Complexity
- Era: 2020s Modern
- Complexity: Medium

## AI prompt keywords
Design a heatmap visualization. Use: color gradient scale (cool to hot), cell-based grid, intensity legend, hover tooltips, geographic or matrix layout, divergent color scheme for +/- values, accessible color alternatives.

## CSS / technical keywords
display: grid, background: linear-gradient for legend, cell hover states, tooltip positioning, color scale (blue→white→red), SVG for geographic, canvas for large datasets

## Implementation checklist
☐ Color scale clear, ☐ Legend visible, ☐ Tooltips informative, ☐ Colorblind alternatives, ☐ Zoom/pan for geo, ☐ Performance for large data

## Design system variables
--heatmap-cool: #0080FF, --heatmap-neutral: #FFFFFF, --heatmap-hot: #FF0000, --cell-size: 24px, --legend-width: 200px, --tooltip-bg: rgba(0,0,0,0.9)
