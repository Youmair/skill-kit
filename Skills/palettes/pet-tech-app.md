---
name: pet-tech-app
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

# Pet Tech App — Color Palette

Playful orange + trust blue

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#F97316` | ![swatch](https://singlecolorimage.com/get/F97316/40x20.png) |
| Secondary | `#FB923C` | ![swatch](https://singlecolorimage.com/get/FB923C/40x20.png) |
| CTA | `#2563EB` | ![swatch](https://singlecolorimage.com/get/2563EB/40x20.png) |
| Background | `#FFF7ED` | ![swatch](https://singlecolorimage.com/get/FFF7ED/40x20.png) |
| Text | `#9A3412` | ![swatch](https://singlecolorimage.com/get/9A3412/40x20.png) |
| Border | `#FED7AA` | ![swatch](https://singlecolorimage.com/get/FED7AA/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #F97316;
  --secondary:  #FB923C;
  --cta:        #2563EB;
  --background: #FFF7ED;
  --text:       #9A3412;
  --border:     #FED7AA;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#F97316',
  secondary:  '#FB923C',
  cta:        '#2563EB',
  background: '#FFF7ED',
  text:       '#9A3412',
  border:     '#FED7AA',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
