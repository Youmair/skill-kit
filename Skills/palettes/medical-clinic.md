---
name: medical-clinic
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

# Medical Clinic — Color Palette

Medical teal + health green

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#0891B2` | ![swatch](https://singlecolorimage.com/get/0891B2/40x20.png) |
| Secondary | `#22D3EE` | ![swatch](https://singlecolorimage.com/get/22D3EE/40x20.png) |
| CTA | `#22C55E` | ![swatch](https://singlecolorimage.com/get/22C55E/40x20.png) |
| Background | `#F0FDFA` | ![swatch](https://singlecolorimage.com/get/F0FDFA/40x20.png) |
| Text | `#134E4A` | ![swatch](https://singlecolorimage.com/get/134E4A/40x20.png) |
| Border | `#CCFBF1` | ![swatch](https://singlecolorimage.com/get/CCFBF1/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #0891B2;
  --secondary:  #22D3EE;
  --cta:        #22C55E;
  --background: #F0FDFA;
  --text:       #134E4A;
  --border:     #CCFBF1;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#0891B2',
  secondary:  '#22D3EE',
  cta:        '#22C55E',
  background: '#F0FDFA',
  text:       '#134E4A',
  border:     '#CCFBF1',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
