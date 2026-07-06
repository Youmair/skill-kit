---
name: analytics-dashboard-palette
type: palette
category: palettes
platforms: [ui-ux-pro-max-skill]
source: local ~/.claude/skills/ui-ux-pro-max/data/colors.csv
license: MIT
url_sources:
  - https://github.com/AnaghaSarmalkar/ui-ux-pro-max
fetched_at: 2026-05-13
status: enriched
---

# Analytics Dashboard — Color Palette

Blue data + amber highlights

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#1E40AF` | ![swatch](https://singlecolorimage.com/get/1E40AF/40x20.png) |
| Secondary | `#3B82F6` | ![swatch](https://singlecolorimage.com/get/3B82F6/40x20.png) |
| CTA | `#F59E0B` | ![swatch](https://singlecolorimage.com/get/F59E0B/40x20.png) |
| Background | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Text | `#1E3A8A` | ![swatch](https://singlecolorimage.com/get/1E3A8A/40x20.png) |
| Border | `#DBEAFE` | ![swatch](https://singlecolorimage.com/get/DBEAFE/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #1E40AF;
  --secondary:  #3B82F6;
  --cta:        #F59E0B;
  --background: #F8FAFC;
  --text:       #1E3A8A;
  --border:     #DBEAFE;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#1E40AF',
  secondary:  '#3B82F6',
  cta:        '#F59E0B',
  background: '#F8FAFC',
  text:       '#1E3A8A',
  border:     '#DBEAFE',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
