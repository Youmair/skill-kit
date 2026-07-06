---
name: construction-architecture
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

# Construction/Architecture — Color Palette

Industrial grey + safety orange

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#64748B` | ![swatch](https://singlecolorimage.com/get/64748B/40x20.png) |
| Secondary | `#94A3B8` | ![swatch](https://singlecolorimage.com/get/94A3B8/40x20.png) |
| CTA | `#F97316` | ![swatch](https://singlecolorimage.com/get/F97316/40x20.png) |
| Background | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Text | `#334155` | ![swatch](https://singlecolorimage.com/get/334155/40x20.png) |
| Border | `#E2E8F0` | ![swatch](https://singlecolorimage.com/get/E2E8F0/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #64748B;
  --secondary:  #94A3B8;
  --cta:        #F97316;
  --background: #F8FAFC;
  --text:       #334155;
  --border:     #E2E8F0;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#64748B',
  secondary:  '#94A3B8',
  cta:        '#F97316',
  background: '#F8FAFC',
  text:       '#334155',
  border:     '#E2E8F0',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
