---
name: restaurant-food-service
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

# Restaurant/Food Service — Color Palette

Appetizing red + warm gold

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#DC2626` | ![swatch](https://singlecolorimage.com/get/DC2626/40x20.png) |
| Secondary | `#F87171` | ![swatch](https://singlecolorimage.com/get/F87171/40x20.png) |
| CTA | `#CA8A04` | ![swatch](https://singlecolorimage.com/get/CA8A04/40x20.png) |
| Background | `#FEF2F2` | ![swatch](https://singlecolorimage.com/get/FEF2F2/40x20.png) |
| Text | `#450A0A` | ![swatch](https://singlecolorimage.com/get/450A0A/40x20.png) |
| Border | `#FECACA` | ![swatch](https://singlecolorimage.com/get/FECACA/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #DC2626;
  --secondary:  #F87171;
  --cta:        #CA8A04;
  --background: #FEF2F2;
  --text:       #450A0A;
  --border:     #FECACA;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#DC2626',
  secondary:  '#F87171',
  cta:        '#CA8A04',
  background: '#FEF2F2',
  text:       '#450A0A',
  border:     '#FECACA',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
