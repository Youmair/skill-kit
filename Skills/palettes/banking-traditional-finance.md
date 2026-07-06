---
name: banking-traditional-finance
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

# Banking/Traditional Finance — Color Palette

Trust navy + premium gold

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#0F172A` | ![swatch](https://singlecolorimage.com/get/0F172A/40x20.png) |
| Secondary | `#1E3A8A` | ![swatch](https://singlecolorimage.com/get/1E3A8A/40x20.png) |
| CTA | `#CA8A04` | ![swatch](https://singlecolorimage.com/get/CA8A04/40x20.png) |
| Background | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Text | `#020617` | ![swatch](https://singlecolorimage.com/get/020617/40x20.png) |
| Border | `#E2E8F0` | ![swatch](https://singlecolorimage.com/get/E2E8F0/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #0F172A;
  --secondary:  #1E3A8A;
  --cta:        #CA8A04;
  --background: #F8FAFC;
  --text:       #020617;
  --border:     #E2E8F0;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#0F172A',
  secondary:  '#1E3A8A',
  cta:        '#CA8A04',
  background: '#F8FAFC',
  text:       '#020617',
  border:     '#E2E8F0',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
