---
name: luxury-premium-brand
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

# Luxury/Premium Brand — Color Palette

Premium black + gold accent

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#1C1917` | ![swatch](https://singlecolorimage.com/get/1C1917/40x20.png) |
| Secondary | `#44403C` | ![swatch](https://singlecolorimage.com/get/44403C/40x20.png) |
| CTA | `#CA8A04` | ![swatch](https://singlecolorimage.com/get/CA8A04/40x20.png) |
| Background | `#FAFAF9` | ![swatch](https://singlecolorimage.com/get/FAFAF9/40x20.png) |
| Text | `#0C0A09` | ![swatch](https://singlecolorimage.com/get/0C0A09/40x20.png) |
| Border | `#D6D3D1` | ![swatch](https://singlecolorimage.com/get/D6D3D1/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #1C1917;
  --secondary:  #44403C;
  --cta:        #CA8A04;
  --background: #FAFAF9;
  --text:       #0C0A09;
  --border:     #D6D3D1;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#1C1917',
  secondary:  '#44403C',
  cta:        '#CA8A04',
  background: '#FAFAF9',
  text:       '#0C0A09',
  border:     '#D6D3D1',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
