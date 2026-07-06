---
name: design-system-component-library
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

# Design System/Component Library — Color Palette

Indigo brand + doc hierarchy

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#4F46E5` | ![swatch](https://singlecolorimage.com/get/4F46E5/40x20.png) |
| Secondary | `#6366F1` | ![swatch](https://singlecolorimage.com/get/6366F1/40x20.png) |
| CTA | `#F97316` | ![swatch](https://singlecolorimage.com/get/F97316/40x20.png) |
| Background | `#EEF2FF` | ![swatch](https://singlecolorimage.com/get/EEF2FF/40x20.png) |
| Text | `#312E81` | ![swatch](https://singlecolorimage.com/get/312E81/40x20.png) |
| Border | `#C7D2FE` | ![swatch](https://singlecolorimage.com/get/C7D2FE/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #4F46E5;
  --secondary:  #6366F1;
  --cta:        #F97316;
  --background: #EEF2FF;
  --text:       #312E81;
  --border:     #C7D2FE;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#4F46E5',
  secondary:  '#6366F1',
  cta:        '#F97316',
  background: '#EEF2FF',
  text:       '#312E81',
  border:     '#C7D2FE',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
