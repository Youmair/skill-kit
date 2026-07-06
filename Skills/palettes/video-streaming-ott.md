---
name: video-streaming-ott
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

# Video Streaming/OTT — Color Palette

Cinema dark + play red

## Tokens

| Role | Hex | Swatch |
|---|---|---|
| Primary | `#0F0F23` | ![swatch](https://singlecolorimage.com/get/0F0F23/40x20.png) |
| Secondary | `#1E1B4B` | ![swatch](https://singlecolorimage.com/get/1E1B4B/40x20.png) |
| CTA | `#E11D48` | ![swatch](https://singlecolorimage.com/get/E11D48/40x20.png) |
| Background | `#000000` | ![swatch](https://singlecolorimage.com/get/000000/40x20.png) |
| Text | `#F8FAFC` | ![swatch](https://singlecolorimage.com/get/F8FAFC/40x20.png) |
| Border | `#312E81` | ![swatch](https://singlecolorimage.com/get/312E81/40x20.png) |

## CSS variables

```css
:root {
  --primary:    #0F0F23;
  --secondary:  #1E1B4B;
  --cta:        #E11D48;
  --background: #000000;
  --text:       #F8FAFC;
  --border:     #312E81;
}
```

## Tailwind config (custom colors)

```js
colors: {
  primary:    '#0F0F23',
  secondary:  '#1E1B4B',
  cta:        '#E11D48',
  background: '#000000',
  text:       '#F8FAFC',
  border:     '#312E81',
}
```

## Related
- [[design-token]] (workflow for managing palettes)
- [[color-system]] (UI design skill)
