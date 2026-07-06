---
name: autonomous-systems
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

# Autonomous Systems — Color Palette

Terminal green + alert red

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#00FF41` | ![swatch](https://singlecolorimage.com/get/00FF41/40x20.png) |
| Secondary | `#008F11` | ![swatch](https://singlecolorimage.com/get/008F11/40x20.png) |
| CTA | `#FF3333` | ![swatch](https://singlecolorimage.com/get/FF3333/40x20.png) |
| Background | `#0D1117` | ![swatch](https://singlecolorimage.com/get/0D1117/40x20.png) |
| Text | `#E6EDF3` | ![swatch](https://singlecolorimage.com/get/E6EDF3/40x20.png) |
| Border | `#30363D` | ![swatch](https://singlecolorimage.com/get/30363D/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #00FF41;
  --secondary:  #008F11;
  --cta:        #FF3333;
  --background: #0D1117;
  --text:       #E6EDF3;
  --border:     #30363D;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#00FF41',
  secondary:  '#008F11',
  cta:        '#FF3333',
  background: '#0D1117',
  text:       '#E6EDF3',
  border:     '#30363D',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
