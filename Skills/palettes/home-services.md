---
name: home-services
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

# Home Services (Plumber/Electrician) — Color Palette

Professional blue + urgent orange

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#1E40AF` | ![swatch](https://singlecolorimage.com/get/1E40AF/40x20.png) |
| Secondary | `#3B82F6` | ![swatch](https://singlecolorimage.com/get/3B82F6/40x20.png) |
| CTA | `#F97316` | ![swatch](https://singlecolorimage.com/get/F97316/40x20.png) |
| Background | `#EFF6FF` | ![swatch](https://singlecolorimage.com/get/EFF6FF/40x20.png) |
| Text | `#1E3A8A` | ![swatch](https://singlecolorimage.com/get/1E3A8A/40x20.png) |
| Border | `#BFDBFE` | ![swatch](https://singlecolorimage.com/get/BFDBFE/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #1E40AF;
  --secondary:  #3B82F6;
  --cta:        #F97316;
  --background: #EFF6FF;
  --text:       #1E3A8A;
  --border:     #BFDBFE;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#1E40AF',
  secondary:  '#3B82F6',
  cta:        '#F97316',
  background: '#EFF6FF',
  text:       '#1E3A8A',
  border:     '#BFDBFE',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
