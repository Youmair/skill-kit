---
name: gaming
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

# Gaming — Color Palette

Neon purple + rose action

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#7C3AED` | ![swatch](https://singlecolorimage.com/get/7C3AED/40x20.png) |
| Secondary | `#A78BFA` | ![swatch](https://singlecolorimage.com/get/A78BFA/40x20.png) |
| CTA | `#F43F5E` | ![swatch](https://singlecolorimage.com/get/F43F5E/40x20.png) |
| Background | `#0F0F23` | ![swatch](https://singlecolorimage.com/get/0F0F23/40x20.png) |
| Text | `#E2E8F0` | ![swatch](https://singlecolorimage.com/get/E2E8F0/40x20.png) |
| Border | `#4C1D95` | ![swatch](https://singlecolorimage.com/get/4C1D95/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #7C3AED;
  --secondary:  #A78BFA;
  --cta:        #F43F5E;
  --background: #0F0F23;
  --text:       #E2E8F0;
  --border:     #4C1D95;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#7C3AED',
  secondary:  '#A78BFA',
  cta:        '#F43F5E',
  background: '#0F0F23',
  text:       '#E2E8F0',
  border:     '#4C1D95',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
