---
name: coworking-space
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

# Coworking Space — Color Palette

Energetic amber + booking blue

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#F59E0B` | ![swatch](https://singlecolorimage.com/get/F59E0B/40x20.png) |
| Secondary | `#FBBF24` | ![swatch](https://singlecolorimage.com/get/FBBF24/40x20.png) |
| CTA | `#2563EB` | ![swatch](https://singlecolorimage.com/get/2563EB/40x20.png) |
| Background | `#FFFBEB` | ![swatch](https://singlecolorimage.com/get/FFFBEB/40x20.png) |
| Text | `#78350F` | ![swatch](https://singlecolorimage.com/get/78350F/40x20.png) |
| Border | `#FDE68A` | ![swatch](https://singlecolorimage.com/get/FDE68A/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #F59E0B;
  --secondary:  #FBBF24;
  --cta:        #2563EB;
  --background: #FFFBEB;
  --text:       #78350F;
  --border:     #FDE68A;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#F59E0B',
  secondary:  '#FBBF24',
  cta:        '#2563EB',
  background: '#FFFBEB',
  text:       '#78350F',
  border:     '#FDE68A',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
