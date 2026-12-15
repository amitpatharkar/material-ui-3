# Shape

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Overview and principles
- Abstract shapes add emphasis and decoration; Material shapes support built-in morphing. Rectangles are fully rounded by default, and individual corners can be adjusted for asymmetry.
- May 2025 (M3 Expressive) added 35 library shapes and shape morphing (Figma kit, Jetpack Compose), new principles and art direction, and new radius tokens: large increased 20dp, extra large increased 32dp, extra extra large 48dp. "Full" now means fully rounded (previously 50% of size).
- Principles:
  - Pair shape with type: M3 shapes echo the roundness of Google Sans Flex.
  - Morph shapes to connect function and feeling: interaction states (selected), actions in progress (someone typing, loading), environmental change (sound, temperature, time of day); consider tap, swipe, scroll, release, long press.
  - Embrace tension: mixing square and round, or unusual shapes, makes designs more memorable; use it to show state, draw attention, or improve aesthetics.
  - Versatile, not semantic: don't give one shape a fixed meaning (a wavy indicator doesn't mean "progress"; waves can be button containers too).
  - Use abstract shapes sparingly and intentionally; clarity comes first, and shapes without a reason add clutter.
  - Decorative moments (graphics, photo crops, avatar masks, non-interactive elements) allow the most freedom.
  - 2.5D: layered shape and motion can suggest depth and volume.

## Corner radius scale
- All rectangular components (buttons, carousels, dialogs…) use a ten-step, roundness-based scale (M2 had three size-based levels). Corner tokens cover whole shapes and individual corners.
  - None 0dp; extra small 4dp; small 8dp; medium 12dp; large 16dp; large increased 20dp; extra large 28dp; extra large increased 32dp; extra extra large 48dp; full = fully rounded.
- Symmetric shapes have all corners equal; asymmetric shapes use the same scale per corner. Closely grouped items (menus, split buttons) use asymmetric "inner corners", whose tokens map to individual corner tokens.
- Customizing (encouraged for hero moments and custom components):
  - Change a style's size (for example, medium), which affects every component mapped to it unless overridden (cards, small FAB).
  - Remap one component to a different style (buttons default to full; remap to small or medium if less rounding is wanted).
  - Switch the family from rounded to cut (straight corners); add padding on dense components because cuts clip more than curves. Avoid large or full corners on dense components such as cards.
  - Intentionally rounder shapes and square ↔ full switches add variety.
- Optical roundness for nested shapes: inner radius = outer radius − padding (for example, 48 − 14 = 34dp); never reuse the outer radius on the inner shape.
- The shape library is mainly for visual elements; avoid unusual shapes on text-heavy containers; use them sparingly for emphasis and delight.

## Shape morph
- Library shapes can morph into one another. Used in the standard button group (interaction feedback) and the loading indicator (progress). Available through Compose's Shapes API; not on web yet. Uses the expressive motion scheme by default, switchable to standard.
