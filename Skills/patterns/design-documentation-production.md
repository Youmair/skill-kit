---
name: design-documentation-production
type: ux-pattern / designmd-ai-community
category: patterns
platforms: [designmd-ai]
source_url: https://designmd.ai/brunopetrovic/design-documentation-production
download_endpoint: https://designmd.ai/api/v1/kits/brunopetrovic/design-documentation-production/download
license: CC-BY-SA
composable: false
license_note: designmd.ai per-kit license (MIT/CC0/CC-BY/CC-BY-SA); treated as CC-BY-SA for ShareAlike safety
fetched_at: 2026-05-13
status: enriched
---

---
version: "neuform-top-creators-featured"
name: "Design Documentation & Production"
description: "Design Documentation Pricing Section is designed for comparing plans and supporting conversion decisions. Key features include plan comparison blocks and conversion-oriented actions. It is suitable for subscription pricing pages and plan comparison experiences."
colors:
  primary: "#0052FF"
  secondary: "#000000"
  accent: "#3375FF"
  background: "#000000"
  surface: "#1A1A1A"
  text-primary: "#FFFFFF"
  text-secondary: "#A1A1AA"
  border: "#242424"
typography:
  display-lg:
    fontFamily: "Inter"
    fontSize: "64px"
    fontWeight: 500
    lineHeight: "1.04"
    letterSpacing: "0"
  body-md:
    fontFamily: "Inter"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: "1.6"
  label-md:
    fontFamily: "JetBrains Mono"
    fontSize: "12px"
    fontWeight: 600
    lineHeight: "1.2"
spacing:
  base: "8px"
  gap: "16px"
  card-padding: "24px"
  section-padding: "80px"
rounded:
  card: "16px"
  control: "8px"
  pill: "9999px"
components:
  card:
    background: "Use the surface token with subtle borders and HTML-matched shadow depth"
    radius: "Match the declared card radius token"
  button:
    background: "Use primary or accent colors for the main action"
    radius: "Use the control or pill radius based on the source HTML"
---
# Design Documentation & Production
Source: Neuform Featured templates from top creators. Author: Sourasith Phomhome (@madebysourasith). Views: 20; favorites: 6; remixes: 3.
Tags: pricing, section, animated, bento, billing, cta.
## Overview
Design Documentation Pricing Section is designed for comparing plans and supporting conversion decisions. Key features include plan comparison blocks and conversion-oriented actions. It is suitable for subscription pricing pages and plan comparison experiences.

Caleb Edit ⌘ E Duplicate ⌘ D Delete ⌫ Jake Martin Let's get organized with the task We transform scattered inputs into structured technical requirements and a clear, workable design plan, ensuring every concept is pract…
## Composition
Use the attached HTML reference as the source of truth. Preserve the visible hierarchy, first-screen composition, section rhythm, density, and interaction tone before adapting copy or content.
Key visible headings include: Let's get organized with the task; We design in CAD according to the standard; We release the design documentation ready for production; Checking the numbers.
## Colors
Anchor the palette in primary #0052FF, secondary #000000, accent #3375FF, background #000000, surface #1A1A1A, text-primary #FFFFFF. Keep background, surface, text, and border roles distinct so generated layouts retain the same contrast pattern as the source.
## Typography
Use Inter for display moments and Inter for body copy unless the HTML clearly demands a compatible fallback. Labels and technical metadata should use JetBrains Mono or an equivalent mono face.
## Layout
Keep spacing deliberate and stable. Favor the same grid direction, max-width behavior, card density, and responsive stacking seen in the HTML. Do not replace distinctive source structures with generic SaaS sections.
## Components
Authentication and CTA controls should preserve the source button hierarchy, input density, and focused conversion path.
## Motion
Preserve existing motion cues such as masked reveals, staggered entrance, hover lift, scroll-triggered transitions, and ambient movement. Keep easing smooth and restrained.
## WebGL & Effects

If the source includes canvas, WebGL, Three.js, gradients, particles, or atmospheric effects, rebuild them as supporting layers behind the content. Keep effects performant, responsive, and secondary to the interface.

## Guardrails
- Do not flatten the source into a generic card grid.
- Do not swap the color mode unless the source clearly supports it.
- Preserve the first viewport signal, focal object, and visual density.
- Keep buttons, cards, and badges aligned to the same radius and border language.
