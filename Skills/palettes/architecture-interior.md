---
name: architecture-interior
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

# Architecture / Interior — Color Palette

Minimal black + accent gold

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#171717` | ![swatch](https://singlecolorimage.com/get/171717/40x20.png) |
| Secondary | `#404040` | ![swatch](https://singlecolorimage.com/get/404040/40x20.png) |
| CTA | `#D4AF37` | ![swatch](https://singlecolorimage.com/get/D4AF37/40x20.png) |
| Background | `#FFFFFF` | ![swatch](https://singlecolorimage.com/get/FFFFFF/40x20.png) |
| Text | `#171717` | ![swatch](https://singlecolorimage.com/get/171717/40x20.png) |
| Border | `#E5E5E5` | ![swatch](https://singlecolorimage.com/get/E5E5E5/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #171717;
  --secondary:  #404040;
  --cta:        #D4AF37;
  --background: #FFFFFF;
  --text:       #171717;
  --border:     #E5E5E5;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#171717',
  secondary:  '#404040',
  cta:        '#D4AF37',
  background: '#FFFFFF',
  text:       '#171717',
  border:     '#E5E5E5',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
