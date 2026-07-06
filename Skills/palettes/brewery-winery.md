---
name: brewery-winery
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

# Brewery/Winery — Color Palette

Deep burgundy + craft gold

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#7C2D12` | ![swatch](https://singlecolorimage.com/get/7C2D12/40x20.png) |
| Secondary | `#B91C1C` | ![swatch](https://singlecolorimage.com/get/B91C1C/40x20.png) |
| CTA | `#CA8A04` | ![swatch](https://singlecolorimage.com/get/CA8A04/40x20.png) |
| Background | `#FEF2F2` | ![swatch](https://singlecolorimage.com/get/FEF2F2/40x20.png) |
| Text | `#450A0A` | ![swatch](https://singlecolorimage.com/get/450A0A/40x20.png) |
| Border | `#FECACA` | ![swatch](https://singlecolorimage.com/get/FECACA/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #7C2D12;
  --secondary:  #B91C1C;
  --cta:        #CA8A04;
  --background: #FEF2F2;
  --text:       #450A0A;
  --border:     #FECACA;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#7C2D12',
  secondary:  '#B91C1C',
  cta:        '#CA8A04',
  background: '#FEF2F2',
  text:       '#450A0A',
  border:     '#FECACA',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
