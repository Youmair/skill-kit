---
name: maptrack
type: ux-pattern / designmd-ai-community
category: patterns
platforms: [designmd-ai]
source_url: https://designmd.ai/chef/maptrack
download_endpoint: https://designmd.ai/api/v1/kits/chef/maptrack/download
license: CC-BY-SA
composable: false
license_note: designmd.ai per-kit license (MIT/CC0/CC-BY/CC-BY-SA); treated as CC-BY-SA for ShareAlike safety
fetched_at: 2026-05-13
status: enriched
---

# MapTrack Design System

## Overview

MapTrack is a location-aware, overlay-centric design system built for map-based and location tracking mobile apps. It layers informational panels, route cards, and point-of-interest markers above a persistent map canvas without obstructing the spatial context. The teal-orange-navy palette provides strong contrast against varied map tiles. Every component is designed for wayfinding clarity, supporting both driving and walking navigation patterns with thumb-friendly controls.

---

## Colors

- **Primary** (#0D9488): Teal -- routes, active tracking, main actions
- **Secondary** (#F97316): Orange -- POI highlights, alerts, ETA
- **Tertiary** (#1E3A5F): Navy -- overlays, navigation bars
- **Background** (#FFFFFF): Base behind map, loading states
- **Surface** (#FFFFFF): Overlay cards, bottom sheets
- **Success** (#10B981): Arrived, route completed
- **Warning** (#F97316): Traffic delay, low battery warning
- **Error** (#EF4444): Off-route, GPS signal lost
- **Info** (#0D9488): ETA updates, navigation hints

## Typography

- **Headline Font**: Urbanist
- **Body Font**: Open Sans
- **Mono Font**: JetBrains Mono

- **Display**: Urbanist 34px bold, 42px line height
- **Headline**: Urbanist 26px bold, 34px line height
- **Subhead**: Urbanist 20px semibold, 28px line height
- **Body Large**: Open Sans 17px regular, 26px line height
- **Body**: Open Sans 15px regular, 24px line height
- **Body Small**: Open Sans 13px regular, 20px line height
- **Caption**: Open Sans 12px semibold, 18px line height
- **Overline**: Open Sans 11px semibold, 16px line height
- **Code**: JetBrains Mono 13px regular, 20px line height

---

## Spacing

- **Base unit:** 6px
- **Scale:** 6 / 12 / 18 / 24 / 30 / 36 / 48 / 60 / 72
- **Component padding:** 12px (compact) | 18px (default) | 24px (relaxed)
- **Section spacing:** 30px between overlay sections, 12px between related items
- **Map overlays:** 12px from screen edges, 18px from bottom safe area

## Border Radius

- **None** (0px): Full-width status bars, map controls
- **Small** (6px): Badges, small chips
- **Medium** (12px): Overlay cards, inputs, buttons
- **Large** (16px): Bottom sheets, route panels
- **XL** (24px): Expanded sheets, search overlays
- **Full** (9999px): Map pins, FABs, pill-shaped controls

## Elevation

Material shadows for overlays floating above the map surface.
- **Subtle**: 1px offset, 3px blur, #000000 at 8%; 1px offset, 2px blur, #000000 at 6%. Search bar, resting cards.
- **Medium**: 4px offset, 12px blur, #000000 at 10%; 2px offset, 4px blur, #000000 at 6%. Route cards, FAB.
- **Large**: 12px offset, 32px blur, #000000 at 15%; 4px offset, 8px blur, #000000 at 8%. Bottom sheets, modals.
- **Overlay**: 20px offset, 48px blur, #000000 at 20%. Full-screen overlays.

## Components

### Buttons
- **Primary**: #0D9488 fill, #FFFFFF text, no border, #0F766E fill.
- **Secondary**: #FFFFFF fill, #0D9488 text, 1px #0D9488 border, #F0FDFA fill.
- **Ghost**: transparent fill, #475569 text, no border, #F1F5F9 fill.
- **Destructive**: #EF4444 fill, #FFFFFF text, no border, #DC2626 fill.
- **Sizes**: Small (36px height, 14px pad) | Medium (48px, 18px) | Large (56px, 24px)
- **FAB**: 56px circle, radius Full, shadow Medium, Primary background, location/navigate icon
- **Disabled**: 40% opacity, no press feedback
- **Touch target**: Minimum 44px on all interactive elements

### Cards
** Background #FFFFFF, border none, radius 12px, padding 18px, shadow Subtle **default, ** Background #FFFFFF, border none, radius 16px, padding 18px, shadow Medium **elevated.
- Route cards display origin/destination with a vertical route line (teal), duration, and distance
- POI cards show thumbnail, name, category chip, and distance badge

### Inputs
- **Default**: #E2E8F0 border, #F8FAFC fill, no shadow.
- **Hover**: #CBD5E1 border, #F8FAFC fill, no shadow.
- **Focus**: #0D9488 border, #FFFFFF fill, 3px ring #0D9488 at 12% shadow.
- **Error**: #EF4444 border, #FEF2F2 fill, 3px ring #EF4444 at 10% shadow.
- **Disabled**: #F1F5F9 border, #F8FAFC fill, no shadow.
** 13px, weight 600, color Text Primary, 6px below label **label, ** 12px, color Text Secondary; error helper uses Error color **helper text, 48px height, pill shape (radius Full), leading search icon search input.

### Chips
** Background #F0FDFA, text #0D9488, radius Full, padding 6px 14px, toggleable **filter chip, ** Semantic background at 12% opacity, semantic text, radius Full, padding 6px 12px **status chip, Restaurants=orange, Transit=teal, Parking=navy, Gas=amber category chips.

### Lists
56px, padding 12px 18px row height, 1px #F1F5F9 between rows (inset 18px) divider, background #F1F5F9, 100ms feedback press, background #F0FDFA, left border 3px #0D9488 active/selected.
- Location list rows show icon, name, address, and distance in a structured layout

### Checkboxes
22px square, radius 6px. 44px touch target. Unchecked: border 2px #CBD5E1, background transparent. Checked: background #0D9488, white checkmark icon. Focus: ring 3px ring #0D9488 at 15%. Disabled: 35% opacity.

### Radio Buttons
22px circle. border 2px #CBD5E1, background transparent unselected, 44px touch target. Selected: border 2px #0D9488, inner dot 10px #0D9488. Focus: ring 3px ring #0D9488 at 15%. Disabled: 35% opacity.

### Tooltips
#1E3A5F, text: #FFFFFF, radius 10px, padding 8px 14px fill. 13px Open Sans regular. 6px, matching background arrow, 200px max width, 300ms on long-press (mobile), immediate on hover (tablet) delay.
---

## Do's and Don'ts

1. **Do** keep the map visible behind overlay elements -- use translucent or partial-height sheets.
2. **Do** use the teal primary color for route lines and navigation actions for instant recognition.
3. **Don't** cover more than 40% of the map viewport with bottom sheets at their resting position.
4. **Do** provide a "recenter" FAB that returns the map to the user's current location.
5. **Don't** place interactive elements within 12px of screen edges -- respect thumb ergonomics.
6. **Do** animate route lines drawing on the map using a teal stroke with a directional gradient.
7. **Don't** auto-zoom the map without user consent -- sudden viewport changes are disorienting.
8. **Do** use orange for time-sensitive information (ETA, delays) to create urgency contrast.
9. **Don't** display dense text on map markers -- use icons and reveal details on tap.
10. **Do** support both light and dark map tile modes and adjust overlay contrast accordingly.
