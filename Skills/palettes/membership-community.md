---
name: membership-community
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

# Membership/Community — Color Palette

Community purple + join green

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#7C3AED` | ![swatch](https://singlecolorimage.com/get/7C3AED/40x20.png) |
| Secondary | `#A78BFA` | ![swatch](https://singlecolorimage.com/get/A78BFA/40x20.png) |
| CTA | `#22C55E` | ![swatch](https://singlecolorimage.com/get/22C55E/40x20.png) |
| Background | `#FAF5FF` | ![swatch](https://singlecolorimage.com/get/FAF5FF/40x20.png) |
| Text | `#4C1D95` | ![swatch](https://singlecolorimage.com/get/4C1D95/40x20.png) |
| Border | `#DDD6FE` | ![swatch](https://singlecolorimage.com/get/DDD6FE/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #7C3AED;
  --secondary:  #A78BFA;
  --cta:        #22C55E;
  --background: #FAF5FF;
  --text:       #4C1D95;
  --border:     #DDD6FE;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#7C3AED',
  secondary:  '#A78BFA',
  cta:        '#22C55E',
  background: '#FAF5FF',
  text:       '#4C1D95',
  border:     '#DDD6FE',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
