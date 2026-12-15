# Button Groups

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Button groups: overview and specs (new May 2025)
- Two variants: standard and connected. Connected replaces the segmented button (no longer recommended). Buttons morph shape when pressed or selected. Work with every button size (XS, S, M, L, XL); default shape round or square; single-select, multi-select or selection-required. Can hold buttons and icon buttons in any mix.
- The group is an invisible container that adds padding and adjusts button shapes; it has no colors of its own. Buttons inside use filled, tonal, outlined or elevated styles (or toggle versions). Avoid standard icon buttons and text buttons, which have no container.
- Interaction:
  - Standard: pressing or selecting a button changes its width, shape and padding and briefly squeezes its neighbors. A selected toggle switches between square and round, with color per button specs.
  - Connected: only the pressed or selected button changes shape; neighbors are unaffected.
- Padding:
  - Standard groups: XS 18dp, S 12dp, M/L/XL 8dp between buttons (keeps 48dp targets).
  - Connected groups: always 2dp between buttons. Round connected groups have a fully round outside with square-ish inner corners of XS 4, S 8, M 8, L 16, XL 20dp; square connected groups use those same values on the outer corners.
  - XS and S connected buttons have 48dp targets and at least 48dp width.
- Groups follow the height and density of the buttons inside.

## Button groups: guidelines
- Standard groups make neighbors react: the selected button changes shape and width (a toggle also changes color), and adjacent buttons shift and briefly resize.
  - Mix variants, widths and colors to show importance and group related actions.
  - By default every button in a standard group has the same size and shape. Use multiple sizes only for hero moments. Use a different shape only for the selected button or for meaning and contrast.
- Connected groups are for selecting options, switching views and sorting, without affecting neighbors; they replace segmented buttons.
  - Use them for related content with toggle buttons (single- or multi-select), not when nothing can be toggled.
  - Don't mix color styles inside a connected group (it muddies selection).
- Container: a standard group hugs its buttons and has padding so animations don't disturb the layout. A connected group stretches to the width of its surface, widening the buttons; add a maximum width in large windows.
- Adaptive:
  - Keep groups on a single line (never wrap). Stacking several groups is fine, but they don't interact vertically.
  - Fixed sizing: set width (narrow to wide), size (XS–XL) and padding per breakpoint. Flexible sizing: widths grow or shrink automatically until every flexible button reaches its maximum.
  - Don't stretch icon buttons beyond the wide setting.
  - Use smaller, narrower buttons on compact and larger, wider ones on large or extra-large, keeping the primary action the most prominent at every size.
  - Trailing buttons can collapse into an overflow menu (placed at the trailing end) on small screens. Buttons outside the group (for example, end call) aren't affected.
- Behavior: pressing changes width and shape (in standard groups, neighbors' widths too; in connected groups, only the pressed button's shape). Selecting switches round ↔ square.

## Button groups: accessibility
- Every button in a group must be reachable, and its selected state identifiable. Each needs a ≥ 48×48dp target; XS and S groups have extra inner padding for this, so don't reduce it.
- The container isn't focusable: Tab lands on the first button, arrow keys move within the group, Space or Enter activates. Don't label the container; label each button following button and icon button guidance.

## Segmented buttons (no longer recommended in Expressive; use the connected button group)
- Overview: segments with icons, labels or both; single-select or multi-select; for simple choices among 2–5 items (more or complex choices → chips). Available in Flutter, Compose and MDC-Android, not web. From M2: new colors, optional check icon for selection, 40dp height, fully rounded corners, sentence-case labels, and a rename (formerly "toggle buttons") with two official variants.
- Specs:
  - Parts: container, segments, optional icon, label text.
  - Colors: outline (border), on surface (text/icons), secondary container with on secondary container (selected).
  - Measurements: width from labels; each segment = container width ÷ number of segments; 40dp tall; 1dp outline; centered labels; at least 12dp side padding; 8dp between elements; 48dp targets.
  - Density reduces height only, 4dp per step.
- Guidelines:
  - For selecting options, switching views or sorting.
  - Single-select: one choice (for example, beverage size). Multi-select: zero to all (for example, price filters).
  - 2–5 segments, clearly divided; more than five → chips. Fully rounded container.
  - Icon-only segments must be unambiguous; don't mix icon-only and text labels. Labels short and of similar length, never wrapping.
  - Keep margins from viewport edges; cap padding on large screens so it doesn't stretch full width. Can sit on bottom sheets or full-screen dialogs.
  - When segments have icon plus label, the icon becomes a checkmark when selected.
- Accessibility:
  - Tab reaches the control; arrow keys move between segments; Space or Enter toggles (in multi-select it can select or deselect).
  - Outline ≥ 3:1 against the surface; selection shown by both checkmark and color.
  - Focus starts on the first segment (leftmost in LTR, rightmost in RTL) regardless of selection.
  - Labels come from visible text; icon-only segments describe the meaning (for example, one currency symbol = inexpensive). Single-select behaves as a radio group; multi-select as checkboxes.
