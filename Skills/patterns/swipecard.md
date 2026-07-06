---
name: swipecard
type: ux-pattern / designmd-ai-community
category: patterns
platforms: [designmd-ai]
source_url: https://designmd.ai/chef/swipecard
download_endpoint: https://designmd.ai/api/v1/kits/chef/swipecard/download
license: CC-BY-SA
composable: false
license_note: designmd.ai per-kit license (MIT/CC0/CC-BY/CC-BY-SA); treated as CC-BY-SA for ShareAlike safety
fetched_at: 2026-05-13
status: enriched
---

# SwipeCard Design System

## Overview

SwipeCard is a card-swiping, decision-focused design system crafted for Tinder-style card-based selection apps. It centers the experience on large, visually rich cards with generous rounded corners and dramatic stacked shadows that create physical depth. The pink-green-red palette maps directly to accept, like, and reject actions. Every component is designed for rapid, gestural decision-making with satisfying visual feedback on each swipe.

---

## Colors

- **Primary** (#EC4899): Pink -- brand accent, like/favorite action
- **Secondary** (#22C55E): Green -- accept, approve, match
- **Tertiary** (#EF4444): Red -- reject, pass, dismiss
- **Background** (#FAFAFA): Page background
- **Surface** (#FFFFFF): Swipe cards, panels
- **Success** (#22C55E): Match confirmed, accepted
- **Warning** (#F59E0B): Boost active, premium feature
- **Error** (#EF4444): Rejected, report submitted
- **Info** (#3B82F6): Profile tips, suggestions

## Typography

- **Headline Font**: Poppins
- **Body Font**: Nunito
- **Mono Font**: Fira Code

- **Display**: Poppins 36px bold, 44px line height
- **Headline**: Poppins 28px bold, 36px line height
- **Subhead**: Poppins 22px semibold, 30px line height
- **Body Large**: Nunito 18px regular, 28px line height
- **Body**: Nunito 16px regular, 26px line height
- **Body Small**: Nunito 14px regular, 22px line height
- **Caption**: Nunito 12px semibold, 18px line height
- **Overline**: Poppins 11px bold, 16px line height
- **Code**: Fira Code 14px regular, 22px line height

---

## Spacing

- **Base unit:** 8px
- **Scale:** 8 / 16 / 24 / 32 / 40 / 48 / 64 / 80 / 96
- **Component padding:** 16px (compact) | 24px (default) | 32px (relaxed)
- **Section spacing:** 48px between major sections, 24px between related groups
- **Card stack:** 8px vertical offset between stacked cards, 4px horizontal offset

## Border Radius

- **None** (0px): Full-width bars, edge dividers
- **Small** (8px): Small chips, tags
- **Medium** (16px): Inputs, small cards, buttons
- **Large** (24px): Swipe cards, primary surfaces
- **XL** (32px): Bottom sheets, modals
- **Full** (9999px): Action buttons (accept/reject), pills

## Elevation

Large, dramatic shadows for stacked card depth.
- **Subtle**: 2px offset, 4px blur, #000000 at 5%. Resting UI elements.
- **Medium**: 4px offset, 12px blur, #000000 at 10%. Buttons, action bar.
- **Large**: 12px offset, 32px blur, #000000 at 15%; 4px offset, 12px blur, #000000 at 8%. Top card in stack.
- **Overlay**: 24px offset, 48px blur, #000000 at 20%. Full-screen overlays.
- **Stack**: 2px offset, 8px blur, #000000 at 8%. Background cards in stack.

## Components

### Buttons
- **Primary**: #EC4899 fill, #FFFFFF text, no border, #DB2777 fill.
- **Secondary**: #FFFFFF fill, #EC4899 text, 2px #EC4899 border, #FDF2F8 fill.
- **Ghost**: transparent fill, #71717A text, no border, #F4F4F5 fill.
- **Destructive**: #EF4444 fill, #FFFFFF text, no border, #DC2626 fill.
- **Sizes**: Small (40px height, 16px pad) | Medium (52px, 20px) | Large (60px, 24px)
- **Action circles**: Accept=64px circle green #22C55E, Reject=64px circle red #EF4444, Super=56px circle pink #EC4899
- **Disabled**: 35% opacity, no press feedback
- **Touch target**: Minimum 48px on all interactive elements

### Cards
** Background #FFFFFF, border none, radius 24px, padding 0 (image bleeds to edges), shadow Large **default, ** Top card gets Large shadow; second card gets Stack shadow offset 8px down and scaled 95%; third card at 90% scale **elevated, 5 swipe cards are full-width minus 24px margin, aspect ratio ~4, right swipe reveals green "LIKE" stamp, left swipe reveals red "NOPE" stamp at 20% threshold swipe overlays.

### Inputs
- **Default**: #E4E4E7 border, #FFFFFF fill, no shadow.
- **Hover**: #D4D4D8 border, #FFFFFF fill, no shadow.
- **Focus**: #EC4899 border, #FFFFFF fill, 3px ring #EC4899 at 12% shadow.
- **Error**: #EF4444 border, #FEF2F2 fill, 3px ring #EF4444 at 10% shadow.
- **Disabled**: #F4F4F5 border, #FAFAFA fill, no shadow.
** 14px, weight 600, color Text Primary, 8px below label **label, ** 12px, color Text Secondary; error helper uses Error color **helper text, 52px, radius 16px for consistency with card aesthetic input height.

### Chips
** Background #FDF2F8, text #EC4899, radius Full, padding 8px 16px, toggleable **filter chip, ** Semantic background at 10% opacity, semantic text, radius Full, padding 6px 14px **status chip.
- Interest/tag chips are tappable with a pressed state that fills with brand color

### Lists
64px, padding 16px 24px row height, 1px #F4F4F5 between rows divider, background #F4F4F5, 100ms feedback press, background #FDF2F8, left border 3px #EC4899 active/selected.
- Match list rows show avatar (48px circle), name, last message preview, and timestamp

### Checkboxes
24px square, radius 8px. 48px touch target. Unchecked: border 2px #D4D4D8, background transparent. Checked: background #EC4899, white checkmark icon, scale pop animation. Focus: ring 3px ring #EC4899 at 15%. Disabled: 30% opacity.

### Radio Buttons
24px circle. border 2px #D4D4D8, background transparent unselected, 48px touch target. Selected: border 2px #EC4899, inner dot 12px #EC4899. Focus: ring 3px ring #EC4899 at 15%. Disabled: 30% opacity.

### Tooltips
#18181B, text: #FFFFFF, radius 16px, padding 10px 16px fill. 14px Nunito regular. 8px, matching background arrow, 240px max width, 400ms on long-press (mobile) delay.
---

## Do's and Don'ts

1. **Do** make the card stack the unmistakable center of the screen -- it is the core interaction.
2. **Do** provide clear visual feedback during swipes (color overlay, rotation, scale change).
3. **Don't** allow more than 3 cards visible in the stack -- it becomes visually noisy.
4. **Do** use spring physics (tension ~180, friction ~12) for card snap-back and dismiss animations.
5. **Don't** use the pink primary for reject actions -- pink is the brand/like color, red is reject.
6. **Do** include haptic feedback at the swipe threshold (the point of no return).
7. **Don't** make swipe cards smaller than 85% of screen width -- they need visual dominance.
8. **Do** use the green/red accept/reject circle buttons as an alternative to swiping for accessibility.
9. **Don't** interrupt the card stack with ads or non-card UI -- maintain the swiping flow.
10. **Do** animate match confirmations with a celebratory overlay (confetti, glow) using brand pink.
