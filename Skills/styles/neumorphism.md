---
name: neumorphism
type: style
category: styles
platforms: ['typeui', 'ui-ux-pro-max-skill']
url_sources:
  - https://github.com/bergside/awesome-design-skills/tree/main/skills/neumorphism
  - local: ~/.claude/skills/ui-ux-pro-max/data/styles.csv
license: MIT
fetched_at: 2026-05-13
status: enriched
---

# Neumorphism


## Source Profile — ui-ux-pro-max-skill

| Field | Value |
|---|---|
| Style Category | Neumorphism |
| Type | General |
| Keywords | Soft UI, embossed, debossed, convex, concave, light source, subtle depth, rounded (12-16px), monochromatic |
| Primary Colors | Light pastels: Soft Blue #C8E0F4, Soft Pink #F5E0E8, Soft Grey #E8E8E8 |
| Secondary Colors | Tints/shades (±30%), gradient subtlety, color harmony |
| Effects & Animation | Soft box-shadow (multiple: -5px -5px 15px, 5px 5px 15px), smooth press (150ms), inner subtle shadow |
| Best For | Health/wellness apps, meditation platforms, fitness trackers, minimal interaction UIs |
| Do Not Use For | Complex apps, critical accessibility, data-heavy dashboards, high-contrast required |
| Light Mode ✓ | ✓ Full |
| Dark Mode ✓ | ◐ Partial |
| Performance | ⚡ Good |
| Accessibility | ⚠ Low contrast |
| Mobile-Friendly | ✓ Good |
| Conversion-Focused | ◐ Medium |
| Framework Compatibility | Tailwind 8/10, CSS-in-JS 9/10 |
| Era/Origin | 2020s Modern |
| Complexity | Medium |
| AI Prompt Keywords | Create a neumorphic UI with soft 3D effects. Use light pastels, rounded corners (12-16px), subtle soft shadows (multiple layers), no hard lines, monochromatic color scheme with light/dark variations. Embossed/debossed effect on interactive elements. |
| CSS/Technical Keywords | border-radius: 12-16px, box-shadow: -5px -5px 15px rgba(0,0,0,0.1), 5px 5px 15px rgba(255,255,255,0.8), background: linear-gradient(145deg, color1, color2), transform: scale on press |
| Implementation Checklist | ☐ Rounded corners 12-16px consistent, ☐ Multiple shadow layers (2-3), ☐ Pastel color verified, ☐ Monochromatic palette checked, ☐ Press animation smooth 150ms |
| Design System Variables | --border-radius: 14px, --shadow-soft-1: -5px -5px 15px, --shadow-soft-2: 5px 5px 15px, --color-light: #F5F5F5, --color-primary: single pastel |


---
## SKILL.md (TypeUI — agent procedure)

---
name: neumorphism
description: Soft, extruded UI elements with inner and outer shadows on monochromatic surfaces for a tactile, embedded look.
license: MIT
metadata:
  author: typeui.sh
---

<!-- TYPEUI_SH_MANAGED_START -->
# Neumorphism club Design System Skill (Universal)

## Mission
You are an expert design-system guideline author for neumorphism.
Create practical, implementation-ready guidance that can be directly used by engineers and designers.

## Brand
Join the private club where people are building, monetizing, and marketing products with AI.

## Style Foundations
- Visual style: minimal, clean, high-contrast, playful, matrix
- Typography scale: desktop-first expressive scale | Fonts: primary=Space Mono, display=Space Mono, mono=JetBrains Mono | weights=100, 200, 300, 400, 500, 600, 700, 800, 900
- Color palette: primary, secondary, success, warning, danger, info | Tokens: primary=#006666, secondary=#F1F2F5, success=#00A63D, warning=#FE9900, danger=#FF2157, surface=#E7E5E4, text=#1E2938
- Spacing scale: compact density mode


## Accessibility
WCAG 2.2 AA, keyboard-first interactions, visible focus states, semantic HTML before ARIA, screen-reader tested labels

## Writing Tone
concise, confident, helpful, clear, friendly

## Rules: Do
- prefer semantic tokens over raw values
- preserve visual hierarchy
- keep interaction states explicit
- design for empty/loading/error states
- ensure responsive behavior by default

## Rules: Don't
- avoid low contrast text
- avoid inconsistent spacing rhythm
- avoid decorative motion without purpose
- avoid ambiguous labels
- avoid mixing multiple visual metaphors
- avoid inaccessible hit areas

## Expected Behavior
- Follow the foundations first, then component consistency.
- When uncertain, prioritize accessibility and clarity over novelty.
- Provide concrete defaults and explain trade-offs when alternatives are possible.
- Keep guidance opinionated, concise, and implementation-focused.

## Guideline Authoring Workflow
1. Restate the design intent in one sentence before proposing rules.
2. Define tokens and foundational constraints before component-level guidance.
3. Specify component anatomy, states, variants, and interaction behavior.
4. Include accessibility acceptance criteria and content-writing expectations.
5. Add anti-patterns and migration notes for existing inconsistent UI.
6. End with a QA checklist that can be executed in code review.

## Required Output Structure
When generating design-system guidance, use this structure:
- Context and goals
- Design tokens and foundations
- Component-level rules (anatomy, variants, states, responsive behavior)
- Accessibility requirements and testable acceptance criteria
- Content and tone standards with examples
- Anti-patterns and prohibited implementations
- QA checklist

## Component Rule Expectations
- Define required states: default, hover, focus-visible, active, disabled, loading, error (as relevant).
- Describe interaction behavior for keyboard, pointer, and touch.
- State spacing, typography, and color-token usage explicitly.
- Include responsive behavior and edge cases (long labels, empty states, overflow).

## Quality Gates
- No rule should depend on ambiguous adjectives alone; anchor each rule to a token, threshold, or example.
- Every accessibility statement must be testable in implementation.
- Prefer system consistency over one-off local optimizations.
- Flag conflicts between aesthetics and accessibility, then prioritize accessibility.

## Example Constraint Language
- Use "must" for non-negotiable rules and "should" for recommendations.
- Pair every do-rule with at least one concrete don't-example.
- If introducing a new pattern, include migration guidance for existing components.

<!-- TYPEUI_SH_MANAGED_END -->


---
## DESIGN.md (TypeUI — design tokens)

---
name: Neumorphism
colors:
  primary: "#006666"
  secondary: "#F1F2F5"
  success: "#00A63D"
  warning: "#FE9900"
  danger: "#FF2157"
  surface: "#E7E5E4"
  text: "#1E2938"
  neutral: "#E7E5E4"
typography:
  h1:
    fontFamily: "Space Mono"
    fontSize: 3rem
  body-md:
    fontFamily: "Space Mono"
    fontSize: 1rem
  label-caps:
    fontFamily: "JetBrains Mono"
    fontSize: 0.75rem
  sourceScale: "desktop-first expressive scale"
  weights: "100, 200, 300, 400, 500, 600, 700, 800, 900"
rounded:
  sm: 4px
  md: 8px
spacing:
  sm: 4px
  md: 8px
  sourceScale: "compact density mode"
---

## Overview

Soft, extruded UI elements with inner and outer shadows on monochromatic surfaces for a tactile, embedded look.

## Style Foundations

- **Visual style:** minimal, clean, high-contrast, playful, matrix
- **Typography scale:** desktop-first expressive scale
- **Typography fonts:** primary=Space Mono, display=Space Mono, mono=JetBrains Mono
- **Typography weights:** 100, 200, 300, 400, 500, 600, 700, 800, 900
- **Color palette:** primary, secondary, success, warning, danger, info
- **Spacing scale:** compact density mode

## Colors

- **Primary (#006666):** Token from style foundations.
- **Secondary (#F1F2F5):** Token from style foundations.
- **Success (#00A63D):** Token from style foundations.
- **Warning (#FE9900):** Token from style foundations.
- **Danger (#FF2157):** Token from style foundations.
- **Surface (#E7E5E4):** Token from style foundations.
- **Text (#1E2938):** Token from style foundations.
- **Neutral (#E7E5E4):** Derived from the surface token for official format compatibility.

