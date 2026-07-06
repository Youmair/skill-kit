---
name: sustainability-esg-platform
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

# Sustainability/ESG Platform — Color Palette

Nature green + ocean blue

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#059669` | ![swatch](https://singlecolorimage.com/get/059669/40x20.png) |
| Secondary | `#10B981` | ![swatch](https://singlecolorimage.com/get/10B981/40x20.png) |
| CTA | `#0891B2` | ![swatch](https://singlecolorimage.com/get/0891B2/40x20.png) |
| Background | `#ECFDF5` | ![swatch](https://singlecolorimage.com/get/ECFDF5/40x20.png) |
| Text | `#064E3B` | ![swatch](https://singlecolorimage.com/get/064E3B/40x20.png) |
| Border | `#A7F3D0` | ![swatch](https://singlecolorimage.com/get/A7F3D0/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #059669;
  --secondary:  #10B981;
  --cta:        #0891B2;
  --background: #ECFDF5;
  --text:       #064E3B;
  --border:     #A7F3D0;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#059669',
  secondary:  '#10B981',
  cta:        '#0891B2',
  background: '#ECFDF5',
  text:       '#064E3B',
  border:     '#A7F3D0',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
