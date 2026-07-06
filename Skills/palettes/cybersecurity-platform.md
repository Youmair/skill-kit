---
name: cybersecurity-platform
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

# Cybersecurity Platform — Color Palette

Matrix green + alert red

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#00FF41` | ![swatch](https://singlecolorimage.com/get/00FF41/40x20.png) |
| Secondary | `#0D0D0D` | ![swatch](https://singlecolorimage.com/get/0D0D0D/40x20.png) |
| CTA | `#FF3333` | ![swatch](https://singlecolorimage.com/get/FF3333/40x20.png) |
| Background | `#000000` | ![swatch](https://singlecolorimage.com/get/000000/40x20.png) |
| Text | `#E0E0E0` | ![swatch](https://singlecolorimage.com/get/E0E0E0/40x20.png) |
| Border | `#1F1F1F` | ![swatch](https://singlecolorimage.com/get/1F1F1F/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #00FF41;
  --secondary:  #0D0D0D;
  --cta:        #FF3333;
  --background: #000000;
  --text:       #E0E0E0;
  --border:     #1F1F1F;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#00FF41',
  secondary:  '#0D0D0D',
  cta:        '#FF3333',
  background: '#000000',
  text:       '#E0E0E0',
  border:     '#1F1F1F',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
