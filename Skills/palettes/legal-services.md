---
name: legal-services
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

# Legal Services — Color Palette

Authority navy + trust gold

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#1E3A8A` | ![swatch](https://singlecolorimage.com/get/1E3A8A/40x20.png) |
| Secondary | `#1E40AF` | ![swatch](https://singlecolorimage.com/get/1E40AF/40x20.png) |
| CTA | `#B45309` | ![swatch](https://singlecolorimage.com/get/B45309/40x20.png) |
| Background | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Text | `#0F172A` | ![swatch](https://singlecolorimage.com/get/0F172A/40x20.png) |
| Border | `#CBD5E1` | ![swatch](https://singlecolorimage.com/get/CBD5E1/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #1E3A8A;
  --secondary:  #1E40AF;
  --cta:        #B45309;
  --background: #F8FAFC;
  --text:       #0F172A;
  --border:     #CBD5E1;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#1E3A8A',
  secondary:  '#1E40AF',
  cta:        '#B45309',
  background: '#F8FAFC',
  text:       '#0F172A',
  border:     '#CBD5E1',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
