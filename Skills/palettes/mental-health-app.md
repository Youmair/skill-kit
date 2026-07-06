---
name: mental-health-app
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

# Mental Health App — Color Palette

Calming lavender + wellness green

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#8B5CF6` | ![swatch](https://singlecolorimage.com/get/8B5CF6/40x20.png) |
| Secondary | `#C4B5FD` | ![swatch](https://singlecolorimage.com/get/C4B5FD/40x20.png) |
| CTA | `#10B981` | ![swatch](https://singlecolorimage.com/get/10B981/40x20.png) |
| Background | `#FAF5FF` | ![swatch](https://singlecolorimage.com/get/FAF5FF/40x20.png) |
| Text | `#4C1D95` | ![swatch](https://singlecolorimage.com/get/4C1D95/40x20.png) |
| Border | `#EDE9FE` | ![swatch](https://singlecolorimage.com/get/EDE9FE/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #8B5CF6;
  --secondary:  #C4B5FD;
  --cta:        #10B981;
  --background: #FAF5FF;
  --text:       #4C1D95;
  --border:     #EDE9FE;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#8B5CF6',
  secondary:  '#C4B5FD',
  cta:        '#10B981',
  background: '#FAF5FF',
  text:       '#4C1D95',
  border:     '#EDE9FE',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
