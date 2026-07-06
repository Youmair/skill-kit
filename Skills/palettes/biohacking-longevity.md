---
name: biohacking-longevity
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

# Biohacking / Longevity — Color Palette

Bio red/blue + vitality green

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#FF4D4D` | ![swatch](https://singlecolorimage.com/get/FF4D4D/40x20.png) |
| Secondary | `#4D94FF` | ![swatch](https://singlecolorimage.com/get/4D94FF/40x20.png) |
| CTA | `#00E676` | ![swatch](https://singlecolorimage.com/get/00E676/40x20.png) |
| Background | `#F5F5F7` | ![swatch](https://singlecolorimage.com/get/F5F5F7/40x20.png) |
| Text | `#1C1C1E` | ![swatch](https://singlecolorimage.com/get/1C1C1E/40x20.png) |
| Border | `#E5E5EA` | ![swatch](https://singlecolorimage.com/get/E5E5EA/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #FF4D4D;
  --secondary:  #4D94FF;
  --cta:        #00E676;
  --background: #F5F5F7;
  --text:       #1C1C1E;
  --border:     #E5E5EA;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#FF4D4D',
  secondary:  '#4D94FF',
  cta:        '#00E676',
  background: '#F5F5F7',
  text:       '#1C1C1E',
  border:     '#E5E5EA',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
