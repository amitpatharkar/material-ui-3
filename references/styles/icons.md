# Icons

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Overview
- Material Symbols are on fonts.google.com/icons, where icons can be recolored, resized and copied with one click. Use the variable font for dynamic styling.
- Three styles: outlined, rounded, sharp. Four axes: weight, fill, optical size, grade. A Figma plugin and a keyline template are available.

## Designing icons
- Simple, modern, friendly, sometimes quirky. Simplify rather than depicting literally; make them graphic and bold, not delicate or loose; keep one style per set.
- Sizes: 24dp is standard (design at 100% scale for pixel accuracy). Optical sizes 20dp (desktop, dense, small visuals) and 40/48dp (display or headline contexts, large screens).
- Layout: content stays in the 20×20dp live area with 2dp padding; it may extend into the padding for extra visual weight, but never past the 24dp trim area.
- Keyline shapes: square 18×18dp, circle 20dp diameter, vertical rectangle 16 wide × 20 tall, horizontal rectangle 20 wide × 16 tall. Place everything on whole pixels.
- Corners: 2dp exterior radius by default. In outlined style, interior corners are square, and strokes 2dp or narrower aren't rounded. Rounded style rounds both inside and outside; sharp style uses 0dp. Don't over-round (hurts legibility) or mix radii.
- Strokes: 2dp, which is regular weight 400 (the range is 100–700). Keep weights consistent with squared terminals. Complex icons may use optical corrections (for example, 1.5dp strokes) that stay faithful to the base geometry.
- Face forward: no tilting, rotating or 3D effects.

## Applying icons
- Material Symbols are the default; legacy Material Icons remain but lack variable axes.
- Outlined: light and clean for dense UIs, with stroke weight that can match typography; some icons stay filled for recognition (full-body people, proprietary marks). Rounded pairs with heavier type, curved logos and circular elements. Sharp gives crisp rectangular corners and stays legible small.
- Axes:
  - Weight 100–700 (also affects size). At 24dp use at least 200; be careful with very heavy weights; apply weight consistently.
  - Fill 0–1, for example unfilled versus filled to show selection in navigation.
  - Grade: fine thickness control with little size change. Match the text font's grade (for example, −25 with −25). Defaults: 0 for dark icons on light backgrounds, −25 for light icons on dark backgrounds (compensates for visual bleed). Positive grade adds emphasis for active states.
  - Optical size 20–48dp keeps stroke thickness appropriate as size changes (scaling a 24dp vector up makes it too heavy). Use 20dp for dense desktop layouts and 40–48dp to highlight primary actions.
- With text: match size and optical weight; shift the symbol baseline down about 11.5% of the text size.
- Accessibility: labels clarify abstract icons and are required for navigation items; omit labels only when reduced visual impact is truly needed and the meaning is still clear. Below 20dp, complex icons and key-action icons need a text label (simple ones like rating stars are fine alone). Targets: 24dp icon → 48dp target; with mouse/keyboard as primary input, a 20dp icon can use a 40dp target.
- Localization: test across ages, cultures and languages; label abstract icons; account for differing tech familiarity; localize metaphors (cart versus bag versus basket). Color and symbol meanings vary (white can mean purity or mourning; owls wisdom or bad omen; red or green as warning).
