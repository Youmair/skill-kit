---
name: real-time-monitoring
type: ux-pattern / dashboard-or-landing-style
category: patterns
platforms: [ui-ux-pro-max-skill]
matched_csv_row: Real-Time Monitoring
source: local ~/.claude/skills/ui-ux-pro-max/data/styles.csv
license: MIT
url_sources:
  - https://github.com/AnaghaSarmalkar/ui-ux-pro-max
fetched_at: 2026-05-13
status: enriched
---

# Real-Time Monitoring

## Type / use case
BI/Analytics

## Keywords / signals
Live data updates, status indicators, alert notifications, streaming data visualization, active monitoring, streaming charts

## Primary colors
Alert colors: critical (red #FF0000), warning (orange #FFA500), normal (green #22C55E), updating (blue animation)

## Secondary colors
Status indicator colors, chart line colors varying by metric, streaming data highlight colors

## Effects & animation
Real-time chart animations, alert pulse/glow, status indicator blink animation, smooth data stream updates, loading effect

## Best for
System monitoring dashboards, DevOps dashboards, real-time analytics, stock market dashboards, live event tracking

## Do not use for
Historical analysis, long-term trend reports, archived data dashboards

## Light / Dark mode
- Light: ✓ Full
- Dark:  ✓ Full

## Performance / Accessibility / Mobile
- Performance: ⚡ Good (real-time load)
- Accessibility: ✓ WCAG AA
- Mobile-friendly: ◐ Medium
- Conversion-focused: ✗ Not applicable

## Framework compatibility
Recharts 9/10, Chart.js 9/10, D3.js 10/10

## Era / Origin / Complexity
- Era: 2020s Modern
- Complexity: Medium

## AI prompt keywords
Design a real-time monitoring dashboard. Use: live status indicators (pulsing), streaming charts, alert notifications, connection status, auto-refresh indicators, critical alerts prominent, system health overview.

## CSS / technical keywords
animation: pulse for live, WebSocket for streaming, position: fixed for alerts, status-dot with animation, chart real-time updates, notification toast, connection indicator

## Implementation checklist
☐ Live updates working, ☐ Alert sounds optional, ☐ Connection status shown, ☐ Auto-refresh indicated, ☐ Critical alerts prominent, ☐ Offline fallback

## Design system variables
--pulse-animation: pulse 2s infinite, --alert-z-index: 1000, --live-indicator: #22C55E, --critical-color: #DC2626, --update-interval: 5s, --toast-duration: 5s
