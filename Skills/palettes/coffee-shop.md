---
name: coffee-shop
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

# Coffee Shop — Color Palette

Coffee brown + warm gold

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#78350F` | ![swatch](https://singlecolorimage.com/get/78350F/40x20.png) |
| Secondary | `#92400E` | ![swatch](https://singlecolorimage.com/get/92400E/40x20.png) |
| CTA | `#FBBF24` | ![swatch](https://singlecolorimage.com/get/FBBF24/40x20.png) |
| Background | `#FEF3C7` | ![swatch](https://singlecolorimage.com/get/FEF3C7/40x20.png) |
| Text | `#451A03` | ![swatch](https://singlecolorimage.com/get/451A03/40x20.png) |
| Border | `#FDE68A` | ![swatch](https://singlecolorimage.com/get/FDE68A/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #78350F;
  --secondary:  #92400E;
  --cta:        #FBBF24;
  --background: #FEF3C7;
  --text:       #451A03;
  --border:     #FDE68A;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#78350F',
  secondary:  '#92400E',
  cta:        '#FBBF24',
  background: '#FEF3C7',
  text:       '#451A03',
  border:     '#FDE68A',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
