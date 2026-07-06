---
name: productivity-tool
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

# Productivity Tool — Color Palette

Teal focus + action orange

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#0D9488` | ![swatch](https://singlecolorimage.com/get/0D9488/40x20.png) |
| Secondary | `#14B8A6` | ![swatch](https://singlecolorimage.com/get/14B8A6/40x20.png) |
| CTA | `#F97316` | ![swatch](https://singlecolorimage.com/get/F97316/40x20.png) |
| Background | `#F0FDFA` | ![swatch](https://singlecolorimage.com/get/F0FDFA/40x20.png) |
| Text | `#134E4A` | ![swatch](https://singlecolorimage.com/get/134E4A/40x20.png) |
| Border | `#99F6E4` | ![swatch](https://singlecolorimage.com/get/99F6E4/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #0D9488;
  --secondary:  #14B8A6;
  --cta:        #F97316;
  --background: #F0FDFA;
  --text:       #134E4A;
  --border:     #99F6E4;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#0D9488',
  secondary:  '#14B8A6',
  cta:        '#F97316',
  background: '#F0FDFA',
  text:       '#134E4A',
  border:     '#99F6E4',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
