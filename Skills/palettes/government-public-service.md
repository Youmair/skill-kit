---
name: government-public-service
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

# Government/Public Service — Color Palette

High contrast navy + blue

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#0F172A` | ![swatch](https://singlecolorimage.com/get/0F172A/40x20.png) |
| Secondary | `#334155` | ![swatch](https://singlecolorimage.com/get/334155/40x20.png) |
| CTA | `#0369A1` | ![swatch](https://singlecolorimage.com/get/0369A1/40x20.png) |
| Background | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Text | `#020617` | ![swatch](https://singlecolorimage.com/get/020617/40x20.png) |
| Border | `#E2E8F0` | ![swatch](https://singlecolorimage.com/get/E2E8F0/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #0F172A;
  --secondary:  #334155;
  --cta:        #0369A1;
  --background: #F8FAFC;
  --text:       #020617;
  --border:     #E2E8F0;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#0F172A',
  secondary:  '#334155',
  cta:        '#0369A1',
  background: '#F8FAFC',
  text:       '#020617',
  border:     '#E2E8F0',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
