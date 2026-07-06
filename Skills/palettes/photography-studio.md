---
name: photography-studio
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

# Photography Studio — Color Palette

Pure black + white contrast

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#18181B` | ![swatch](https://singlecolorimage.com/get/18181B/40x20.png) |
| Secondary | `#27272A` | ![swatch](https://singlecolorimage.com/get/27272A/40x20.png) |
| CTA | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Background | `#000000` | ![swatch](https://singlecolorimage.com/get/000000/40x20.png) |
| Text | `#FAFAFA` | ![swatch](https://singlecolorimage.com/get/FAFAFA/40x20.png) |
| Border | `#3F3F46` | ![swatch](https://singlecolorimage.com/get/3F3F46/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #18181B;
  --secondary:  #27272A;
  --cta:        #F8FAFC;
  --background: #000000;
  --text:       #FAFAFA;
  --border:     #3F3F46;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#18181B',
  secondary:  '#27272A',
  cta:        '#F8FAFC',
  background: '#000000',
  text:       '#FAFAFA',
  border:     '#3F3F46',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
