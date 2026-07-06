---
name: predictive-analytics
type: ux-pattern / dashboard-or-landing-style
category: patterns
platforms: [ui-ux-pro-max-skill]
matched_csv_row: Predictive Analytics
source: local ~/.claude/skills/ui-ux-pro-max/data/styles.csv
license: MIT
url_sources:
  - https://github.com/AnaghaSarmalkar/ui-ux-pro-max
fetched_at: 2026-05-13
status: enriched
---

# Predictive Analytics

## Type / use case
BI/Analytics

## Keywords / signals
Forecast lines, confidence intervals, trend projections, scenario modeling, AI-driven insights, anomaly detection visualization

## Primary colors
Forecast line color (distinct from actual), confidence interval shading, anomaly highlight (red alert), trend colors

## Secondary colors
High confidence (dark color), low confidence (light color), anomaly colors (red/orange), normal trend (green/blue)

## Effects & animation
Forecast line animation on draw, confidence band fade-in, anomaly pulse alert, smoothing function animations

## Best for
Forecasting dashboards, anomaly detection systems, trend prediction dashboards, AI-powered analytics, budget planning

## Do not use for
Historical-only dashboards, simple reporting, real-time operational dashboards

## Light / Dark mode
- Light: ✓ Full
- Dark:  ✓ Full

## Performance / Accessibility / Mobile
- Performance: ⚠ Good (computation)
- Accessibility: ✓ WCAG AA
- Mobile-friendly: ◐ Medium
- Conversion-focused: ✗ Not applicable

## Framework compatibility
Recharts 9/10, Chart.js 9/10, D3.js 10/10

## Era / Origin / Complexity
- Era: 2020s Modern
- Complexity: Medium

## AI prompt keywords
Design a predictive analytics dashboard. Use: forecast lines (dashed), confidence intervals (shaded bands), trend projections, anomaly highlights, scenario toggles, AI insight cards, probability indicators.

## CSS / technical keywords
stroke-dasharray for forecast lines, fill-opacity for confidence bands, anomaly markers (circles), tooltip for predictions, toggle switches for scenarios, gradient for probability

## Implementation checklist
☐ Forecast line distinct, ☐ Confidence bands visible, ☐ Anomalies highlighted, ☐ Scenarios switchable, ☐ Predictions dated, ☐ Accuracy shown

## Design system variables
--forecast-dash: 5 5, --confidence-opacity: 0.2, --anomaly-color: #F59E0B, --prediction-color: #8B5CF6, --scenario-toggle-width: 48px, --ai-accent: #6366F1
