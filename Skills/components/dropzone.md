---
name: dropzone
type: component / designmd-ai-community
category: components
platforms: [designmd-ai]
source_url: https://designmd.ai/chef/dropzone
download_endpoint: https://designmd.ai/api/v1/kits/chef/dropzone/download
license: CC-BY-SA
composable: false
license_note: designmd.ai per-kit license (MIT/CC0/CC-BY/CC-BY-SA); treated as CC-BY-SA for ShareAlike safety
fetched_at: 2026-05-13
status: enriched
---

# DropZone

Bold, hype-driven, streetwear energy.

## Overview

DropZone is a design system for streetwear drops and limited-edition product launches where scarcity creates demand and bold visuals fuel the hype. Built on a dark foundation, the system uses high-contrast neon accents to punch through the darkness with red-orange fire, electric cyan, and signal yellow. Standard density maintains a high-impact visual hierarchy where every element fights for attention in controlled, deliberate ways. Sharp corners and colored glow shadows channel the raw energy of street culture.

## Colors

- **Primary** (#FF3D00): Primary CTAs, drop alerts, buy-now buttons
- **Secondary** (#00E5FF): Links, countdown timers, feature highlights
- **Tertiary** (#FFEA00): Sale badges, limited-edition markers, star ratings
- **Background** (#121212): Global page background, deep black base
- **Surface** (#1E1E1E): Product cards, panels, cart drawer
- **Success** (#00E676)
- **Warning** (#FFEA00)
- **Error** (#FF1744)
- **Info** (#00E5FF)

## Typography

- **Headline Font**: Bebas Neue
- **Body Font**: Work Sans
- **Mono Font**: Space Mono

- **Display**: Bebas Neue 64px regular, 1.0 line height, 0.04em tracking. Drop landing hero text.
- **Headline**: Bebas Neue 44px regular, 1.1 line height, 0.03em tracking. Collection titles, section headers.
- **Subhead**: Bebas Neue 32px regular, 1.2 line height, 0.02em tracking. Product category headings.
- **Body Large**: Work Sans 18px regular, 1.6 line height. Lead paragraphs, product stories.
- **Body**: Work Sans 15px regular, 1.6 line height. Default body text.
- **Body Small**: Work Sans 14px regular, 1.5 line height. Secondary details, size guides.
- **Caption**: Work Sans 12px medium, 1.4 line height, 0.03em tracking. Stock counts, release dates.
- **Overline**: Work Sans 11px bold, 1.2 line height, 0.1em tracking. Drop labels, "SOLD OUT" badges (uppercase).
- **Code**: Space Mono 14px regular, 1.5 line height. Countdown digits, order IDs.

## Spacing

- **Base unit:** 8px
- **Scale:** 4, 8, 12, 16, 24, 32, 48, 64, 96
- **Component padding:** 8px (small), 16px (medium), 24px (large)
- **Section spacing:** 48px (mobile), 64px (tablet), 96px (desktop)

## Border Radius

- **None:** 0px — Product cards, image containers, hero sections
- **Small:** 2px — Badges, inline labels
- **Medium:** 8px — Buttons, inputs, dropdowns
- **Large:** 12px — Modals, overlays
- **XL:** 20px — Promotional feature cards
- **Full:** 9999px — Avatars, notification dots, countdown pill

## Elevation

DropZone uses colored brand shadows that create a neon glow effect on the dark background.
- **Subtle:** 2px offset, 4px blur, #000000 at 40%
- **Medium:** 4px offset, 12px blur, #000000 at 50%, 20px glow #FF3D00 at 8%
- **Large:** 8px offset, 24px blur, #000000 at 60%, 40px glow #FF3D00 at 12%
- **Overlay:** 20px offset, 50px blur, #000000 at 80%
- **Glow Orange:** 20px glow #FF3D00 at 30%, 60px glow #FF3D00 at 10% — Hero CTAs, featured drop cards
- **Glow Cyan:** 20px glow #00E5FF at 25%, 60px glow #00E5FF at 8% — Countdown timers, secondary highlights

## Components

### Buttons
**Primary (Filled)** — `bg: #FF3D00`, `text: #FFFFFF`, `font: Work Sans 14px/700`, `padding: 12px 24px`, `radius: 8px`, `hover: #E63600 with shadow 16px glow #FF3D00 at 40%, `active: #CC3000`
**Secondary (Outline)** — `bg: transparent`, `text: #00E5FF`, `border: 1.5px #00E5FF`, `radius: 8px`, `hover: bg #00E5FF at 8%
**Ghost** — `bg: transparent`, `text: #B0B0B0`, `hover: bg #2A2A2A, text #FAFAFA`
**Destructive** — `bg: #FF1744`, `text: #FFFFFF`, `radius: 8px`, `hover: #D50032`
- **Sizes**: Small `34px h / 10px 16px`, Medium `42px h / 12px 24px`, Large `52px h / 14px 32px`
- **Disabled**: 40% opacity, disabled cursor

### Cards
**Default** — `bg: #1E1E1E`, `border: 1px #333333`, `radius: 0px`, `padding: 0 (image flush) / 16px (content)`, `hover: border #444444`
**Elevated** — `shadow: Medium`, `hover: shadow Large with Glow Orange on featured items`

### Inputs
**Text Input** — `bg: #1E1E1E`, `border: 1px #444444`, `text: #FAFAFA`, `placeholder: #757575`, `radius: 8px`, `padding: 0 14px`, `height: 42px`, `font: Work Sans 15px/400`, `focus: border #FF3D00, ring 3px ring #FF3D00 at 20%, `error: border #FF1744, ring #FF1744 at 20%, `disabled: bg #1A1A1A, 40% opacity`
- **Label**: top, Work Sans, 13px, 500, #B0B0B0
- **Helper text**: 12px, #757575

### Chips
**Filter Chip** — `height: 32px`, `padding: 0 12px`, `radius: 2px`, `border: 1px #444444`, `selected: bg #FF3D00, text #FFFFFF, border #FF3D00`, `hover: bg #2A2A2A`
**Status Chip** — Success: `bg #00E676 at 15%, text #00E676` / Warning: `bg #FFEA00 at 15%, text #FFEA00` / Error: `bg #FF1744 at 15%, text #FF1744`

### Lists
**Default List Item** — `height: 46px`, `padding: 0 16px`, `font: Work Sans 15px/400 #FAFAFA`, `divider: 1px #333333`, `hover: bg #2A2A2A`, `selected: bg #FF3D00 at 10%, text #FF3D00`, `icon variant: 20px icon, 12px gap`

### Checkboxes
18px, border: 1.5px #444444, radius: 3px, checked: bg #FF3D00 border #FF3D00 with white checkmark, indeterminate: bg #FF3D00 with white dash, disabled: 40% opacity, label: Work Sans 14px/400 #B0B0B0 with 8px gap.

### Radio Buttons
18px, border: 1.5px #444444, selected: border #FF3D00 with 6px inner dot #FF3D00, disabled: 40% opacity, label: Work Sans 14px/400 #B0B0B0 with 8px gap.

### Tooltips
#2A2A2A, text: #FAFAFA, font: Work Sans 12px/400, padding: 8px 12px, radius: 6px, max-width: 200px, arrow: 6px, delay: 200ms, position: top preferred, border: 1px #444444 fill.

## Do's and Don'ts
- **Do** use countdown timers prominently for upcoming drops; the secondary cyan glow makes them impossible to miss.
- **Do** lean into bold, oversized Bebas Neue headlines with generous tracking for maximum impact.
- **Do** display stock quantities ("12 left") in real-time near the buy button to drive urgency.
- **Do** use the orange glow shadow on the primary CTA during active drops to create visual heat.
- **Do** design for mobile-first; most drop traffic comes from social media links on phones.
- **Don't** use rounded corners on product cards; the sharp 0px radius is core to the streetwear edge.
- **Don't** soften the dark background with grays lighter than #2A2A2A; maintain the high-contrast dramatic feel.
- **Don't** use the primary red-orange for body text or passive elements; it must always signal action or urgency.
- **Don't** add playful animations or bounce effects; transitions should be fast (150ms) and sharp, not cute.
- **Don't** fabricate scarcity or fake countdown timers; the hype must be authentic or trust collapses instantly.
