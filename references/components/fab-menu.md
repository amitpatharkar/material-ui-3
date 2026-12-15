# Fab Menu

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## FAB menu (new May 2025; Compose Expressive only)
- Opens from a FAB of any size to show 2–6 related actions floating on screen; never from an extended FAB or any other component. Replaces the M2 speed dial and stacked small FABs. Color sets: primary, secondary, tertiary (each with a contrasting close button and items); dynamic color supported.
- Specs:
  - Parts: a close button (replaces the FAB, always 56dp) and up to 6 menu items (measured like medium buttons).
  - Each set pairs a container and on-container color for one element with the solid accent and on-accent for the other, in primary, secondary or tertiary.
  - The menu animates from the FAB's top trailing corner; the close button shares that anchor. FAB margins are 16dp; larger FABs place the menu slightly higher.
  - On web it's a FAB plus the standard menu component, with about a 4dp gap.
- Guidelines:
  - Appears in the same place as its FAB, trailing edge (left in RTL, mirrored). Items must be closely related under one idea (for example, share); no single-item menus; don't mix unrelated actions.
  - Don't use a FAB menu when the FAB sits with a floating toolbar or navigation rail (too much clutter).
  - Match the color set to the FAB style (primary or primary container FAB → primary set, and so on).
  - Every item has a label; keep icons unless absolutely necessary (they distinguish items). Items hug content, with consistent padding, no truncation, no fixed widths, no enlarged containers, and no shape changes (everything stays rounded).
  - Adaptive: any FAB size, chosen to suit the window; stays anchored to the same corner; margins grow from 16dp to 24dp on large and extra-large; web uses a menu for desktop consistency.
  - Behavior: the FAB morphs into the close button and items enter from the top-aligned trailing corner. Don't completely hide an actionable element's focus indicator. Items scroll behind the close button when height is short (landscape phones). Items can container-transform into any surface.
- Accessibility:
  - Elements meet 48dp targets with enough spacing; the close button stays unobstructed.
  - On opening, focus stays on the close button, then moves through items top to bottom. Tab moves; Space or Enter activates.
  - Android labels: close button = "toggle menu", role button, state expanded or collapsed; items = their visible text, role button. On web, follow FAB and menu guidance; the FAB's label describes the menu it opens.
