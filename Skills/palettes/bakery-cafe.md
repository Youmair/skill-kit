---
name: bakery-cafe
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

# Bakery/Cafe — Color Palette

Warm brown + cream white

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#92400E` | ![swatch](https://singlecolorimage.com/get/92400E/40x20.png) |
| Secondary | `#B45309` | ![swatch](https://singlecolorimage.com/get/B45309/40x20.png) |
| CTA | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Background | `#FEF3C7` | ![swatch](https://singlecolorimage.com/get/FEF3C7/40x20.png) |
| Text | `#78350F` | ![swatch](https://singlecolorimage.com/get/78350F/40x20.png) |
| Border | `#FDE68A` | ![swatch](https://singlecolorimage.com/get/FDE68A/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #92400E;
  --secondary:  #B45309;
  --cta:        #F8FAFC;
  --background: #FEF3C7;
  --text:       #78350F;
  --border:     #FDE68A;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#92400E',
  secondary:  '#B45309',
  cta:        '#F8FAFC',
  background: '#FEF3C7',
  text:       '#78350F',
  border:     '#FDE68A',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
