---
name: non-profit-charity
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

# Non-profit/Charity — Color Palette

Compassion blue + action orange

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#0891B2` | ![swatch](https://singlecolorimage.com/get/0891B2/40x20.png) |
| Secondary | `#22D3EE` | ![swatch](https://singlecolorimage.com/get/22D3EE/40x20.png) |
| CTA | `#F97316` | ![swatch](https://singlecolorimage.com/get/F97316/40x20.png) |
| Background | `#ECFEFF` | ![swatch](https://singlecolorimage.com/get/ECFEFF/40x20.png) |
| Text | `#164E63` | ![swatch](https://singlecolorimage.com/get/164E63/40x20.png) |
| Border | `#A5F3FC` | ![swatch](https://singlecolorimage.com/get/A5F3FC/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #0891B2;
  --secondary:  #22D3EE;
  --cta:        #F97316;
  --background: #ECFEFF;
  --text:       #164E63;
  --border:     #A5F3FC;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#0891B2',
  secondary:  '#22D3EE',
  cta:        '#F97316',
  background: '#ECFEFF',
  text:       '#164E63',
  border:     '#A5F3FC',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
