---
name: quantum-computing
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

# Quantum Computing — Color Palette

Quantum cyan + interference purple

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#00FFFF` | ![swatch](https://singlecolorimage.com/get/00FFFF/40x20.png) |
| Secondary | `#7B61FF` | ![swatch](https://singlecolorimage.com/get/7B61FF/40x20.png) |
| CTA | `#FF00FF` | ![swatch](https://singlecolorimage.com/get/FF00FF/40x20.png) |
| Background | `#050510` | ![swatch](https://singlecolorimage.com/get/050510/40x20.png) |
| Text | `#E0E0FF` | ![swatch](https://singlecolorimage.com/get/E0E0FF/40x20.png) |
| Border | `#333344` | ![swatch](https://singlecolorimage.com/get/333344/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #00FFFF;
  --secondary:  #7B61FF;
  --cta:        #FF00FF;
  --background: #050510;
  --text:       #E0E0FF;
  --border:     #333344;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#00FFFF',
  secondary:  '#7B61FF',
  cta:        '#FF00FF',
  background: '#050510',
  text:       '#E0E0FF',
  border:     '#333344',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
