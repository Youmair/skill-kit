---
name: saas-general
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

# SaaS (General) — Color Palette

Trust blue + orange CTA contrast

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#2563EB` | ![swatch](https://singlecolorimage.com/get/2563EB/40x20.png) |
| Secondary | `#3B82F6` | ![swatch](https://singlecolorimage.com/get/3B82F6/40x20.png) |
| CTA | `#F97316` | ![swatch](https://singlecolorimage.com/get/F97316/40x20.png) |
| Background | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Text | `#1E293B` | ![swatch](https://singlecolorimage.com/get/1E293B/40x20.png) |
| Border | `#E2E8F0` | ![swatch](https://singlecolorimage.com/get/E2E8F0/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #2563EB;
  --secondary:  #3B82F6;
  --cta:        #F97316;
  --background: #F8FAFC;
  --text:       #1E293B;
  --border:     #E2E8F0;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#2563EB',
  secondary:  '#3B82F6',
  cta:        '#F97316',
  background: '#F8FAFC',
  text:       '#1E293B',
  border:     '#E2E8F0',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
