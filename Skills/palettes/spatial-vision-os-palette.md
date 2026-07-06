---
name: spatial-vision-os-palette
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

# Spatial / Vision OS — Color Palette

Glass white + system blue

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#FFFFFF` | ![swatch](https://singlecolorimage.com/get/FFFFFF/40x20.png) |
| Secondary | `#E5E5E5` | ![swatch](https://singlecolorimage.com/get/E5E5E5/40x20.png) |
| CTA | `#007AFF` | ![swatch](https://singlecolorimage.com/get/007AFF/40x20.png) |
| Background | `#888888` | ![swatch](https://singlecolorimage.com/get/888888/40x20.png) |
| Text | `#000000` | ![swatch](https://singlecolorimage.com/get/000000/40x20.png) |
| Border | `#CCCCCC` | ![swatch](https://singlecolorimage.com/get/CCCCCC/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #FFFFFF;
  --secondary:  #E5E5E5;
  --cta:        #007AFF;
  --background: #888888;
  --text:       #000000;
  --border:     #CCCCCC;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#FFFFFF',
  secondary:  '#E5E5E5',
  cta:        '#007AFF',
  background: '#888888',
  text:       '#000000',
  border:     '#CCCCCC',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
