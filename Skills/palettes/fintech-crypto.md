---
name: fintech-crypto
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

# Fintech/Crypto — Color Palette

Gold trust + purple tech

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#F59E0B` | ![swatch](https://singlecolorimage.com/get/F59E0B/40x20.png) |
| Secondary | `#FBBF24` | ![swatch](https://singlecolorimage.com/get/FBBF24/40x20.png) |
| CTA | `#8B5CF6` | ![swatch](https://singlecolorimage.com/get/8B5CF6/40x20.png) |
| Background | `#0F172A` | ![swatch](https://singlecolorimage.com/get/0F172A/40x20.png) |
| Text | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Border | `#334155` | ![swatch](https://singlecolorimage.com/get/334155/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #F59E0B;
  --secondary:  #FBBF24;
  --cta:        #8B5CF6;
  --background: #0F172A;
  --text:       #F8FAFC;
  --border:     #334155;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#F59E0B',
  secondary:  '#FBBF24',
  cta:        '#8B5CF6',
  background: '#0F172A',
  text:       '#F8FAFC',
  border:     '#334155',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
