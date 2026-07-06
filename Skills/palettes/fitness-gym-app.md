---
name: fitness-gym-app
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

# Fitness/Gym App — Color Palette

Energy orange + success green

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#F97316` | ![swatch](https://singlecolorimage.com/get/F97316/40x20.png) |
| Secondary | `#FB923C` | ![swatch](https://singlecolorimage.com/get/FB923C/40x20.png) |
| CTA | `#22C55E` | ![swatch](https://singlecolorimage.com/get/22C55E/40x20.png) |
| Background | `#1F2937` | ![swatch](https://singlecolorimage.com/get/1F2937/40x20.png) |
| Text | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Border | `#374151` | ![swatch](https://singlecolorimage.com/get/374151/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #F97316;
  --secondary:  #FB923C;
  --cta:        #22C55E;
  --background: #1F2937;
  --text:       #F8FAFC;
  --border:     #374151;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#F97316',
  secondary:  '#FB923C',
  cta:        '#22C55E',
  background: '#1F2937',
  text:       '#F8FAFC',
  border:     '#374151',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
