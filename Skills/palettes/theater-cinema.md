---
name: theater-cinema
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

# Theater/Cinema — Color Palette

Dramatic dark + spotlight gold

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#1E1B4B` | ![swatch](https://singlecolorimage.com/get/1E1B4B/40x20.png) |
| Secondary | `#312E81` | ![swatch](https://singlecolorimage.com/get/312E81/40x20.png) |
| CTA | `#CA8A04` | ![swatch](https://singlecolorimage.com/get/CA8A04/40x20.png) |
| Background | `#0F0F23` | ![swatch](https://singlecolorimage.com/get/0F0F23/40x20.png) |
| Text | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Border | `#4338CA` | ![swatch](https://singlecolorimage.com/get/4338CA/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #1E1B4B;
  --secondary:  #312E81;
  --cta:        #CA8A04;
  --background: #0F0F23;
  --text:       #F8FAFC;
  --border:     #4338CA;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#1E1B4B',
  secondary:  '#312E81',
  cta:        '#CA8A04',
  background: '#0F0F23',
  text:       '#F8FAFC',
  border:     '#4338CA',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
