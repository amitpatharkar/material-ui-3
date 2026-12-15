# Elevation

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Overview
- Every surface and component has elevation: distance along Z in dp. Tokens encode the distance only (no shadow or color); each platform decides shadows and values. Show elevation with tonal surface color or shadows. Keep components' default elevation and use few levels.
- Changes from M2: shadows only when needed (protection against busy backgrounds, encouraging interaction) rather than at every level; new color mappings that work with dynamic color; elevation expressed as levels.
- Elevation lets surfaces move in front of or behind each other (content scrolling under app bars), shows spatial relationships (a FAB's shadow separates it from cards), and draws focus to the highest surface (a dialog).
- Resting elevation is set per component; don't alter it. Change elevation consistently in response to events or interaction: for example, hover raises all buttons by one level (FAB from level 3 to 4).

## Applying elevation
- Six levels: 0 to +5. Resting states use 0 to +3; +4 and +5 are reserved for interaction states such as hover and drag.
- To read as elevated, a surface needs visible edges, overlap with other surfaces (at rest or in motion), and distance. Separation can come from tone difference (the M3 default), shadow, or scrim.
- Tonal difference shows where surfaces begin and end (an app bar edge shows the list scrolls separately). Interactive surfaces need accessible contrast against what's beneath. Overlapping containers should use different surface roles (roles aren't tied to elevation).
- Shadows: small and sharp means close; large and soft means farther away. Use few levels. Show visible shadows to protect elements over patterned or busy backgrounds (cards, chips, buttons) and to invite interaction (lifting on focus, selection, swipe; lowering when something higher appears).
- Scrims increase contrast under modals and expanded navigation: the scrim color role at 32% opacity.

## Tokens
- Level tokens 0–5; surface tint color is deprecated. Elevation positions components relative to each other; hover or focus usually adds one level.
- Levels in dp, with resting components:
  - Level 5 = 12dp and level 4 = 8dp: interaction only.
  - Level 3 = 6dp: date pickers, modal dialogs, extended FAB, FAB, FAB menu close button, search, time pickers.
  - Level 2 = 3dp: scrolled app bar, menu, navigation bar, rich tooltip, toolbar.
  - Level 1 = 1dp: banner, modal bottom sheet, elevated button, elevated card, elevated chips, modal navigation drawer, modal side sheet.
  - Level 0 = 0dp: unscrolled app bar, filled/tonal/outlined buttons, button groups, filled and outlined cards, carousel, chips, full-screen dialog, FAB or extended FAB inside a navigation rail, FAB menu list items, icon buttons, lists, navigation rail, segmented button, docked side sheet, slider, split button, tabs.
