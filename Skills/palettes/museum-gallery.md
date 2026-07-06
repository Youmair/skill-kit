---
name: museum-gallery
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

# Museum/Gallery — Color Palette

Gallery black + white space

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#18181B` | ![swatch](https://singlecolorimage.com/get/18181B/40x20.png) |
| Secondary | `#27272A` | ![swatch](https://singlecolorimage.com/get/27272A/40x20.png) |
| CTA | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Background | `#FAFAFA` | ![swatch](https://singlecolorimage.com/get/FAFAFA/40x20.png) |
| Text | `#09090B` | ![swatch](https://singlecolorimage.com/get/09090B/40x20.png) |
| Border | `#E4E4E7` | ![swatch](https://singlecolorimage.com/get/E4E4E7/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #18181B;
  --secondary:  #27272A;
  --cta:        #F8FAFC;
  --background: #FAFAFA;
  --text:       #09090B;
  --border:     #E4E4E7;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#18181B',
  secondary:  '#27272A',
  cta:        '#F8FAFC',
  background: '#FAFAFA',
  text:       '#09090B',
  border:     '#E4E4E7',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
