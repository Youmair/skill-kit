---
name: financial-dashboard-palette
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

# Financial Dashboard — Color Palette

Dark bg + green positive indicators

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#0F172A` | ![swatch](https://singlecolorimage.com/get/0F172A/40x20.png) |
| Secondary | `#1E293B` | ![swatch](https://singlecolorimage.com/get/1E293B/40x20.png) |
| CTA | `#22C55E` | ![swatch](https://singlecolorimage.com/get/22C55E/40x20.png) |
| Background | `#020617` | ![swatch](https://singlecolorimage.com/get/020617/40x20.png) |
| Text | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Border | `#334155` | ![swatch](https://singlecolorimage.com/get/334155/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #0F172A;
  --secondary:  #1E293B;
  --cta:        #22C55E;
  --background: #020617;
  --text:       #F8FAFC;
  --border:     #334155;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#0F172A',
  secondary:  '#1E293B',
  cta:        '#22C55E',
  background: '#020617',
  text:       '#F8FAFC',
  border:     '#334155',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
