# All Buttons

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## All buttons (choosing)
- 10 types: button, toggle button, icon button, toggle icon button, split button, standard button group, connected button group, FAB, extended FAB, FAB menu.
- High emphasis (primary or most common action):
  - FAB, extended FAB, FAB menu: the largest and most prominent, for a page's main action (for example, create, compose). The extended FAB is best on large screens; the FAB menu offers several options.
  - Filled button: next most prominent (primary palette); for final or unblocking steps (save, confirm, done).
  - Split button: a key action with alternatives (send, add, create).
  - Standard button group: several key actions, using color, motion and shape (back, pause, next).
- Medium emphasis:
  - Tonal (secondary palette): final, unblocking or supporting actions.
  - Elevated (secondary palette plus shadow): only to separate from patterned backgrounds.
  - Outlined: actions that need attention but aren't primary ("see all", "add to cart"), and for changing your mind or leaving a flow.
- Low emphasis:
  - Connected button group: related options that change the visible content (walk/bike/drive).
  - Text button: non-essential actions (learn more, change account).
  - Icon button: the most compact and subtle; optional extras (bookmark, star, print).
- Hierarchy: one high-emphasis button per screen; others visibly less important through color styles. Valid pairings: filled + text, filled + outlined, outlined + text, a filled button alone for one key action. Place buttons side by side rather than stacked when there's room.

## Buttons: overview
- Two variants: default and toggle. Optional leading icon. Color styles: elevated, filled, tonal, outlined, text. Sizes: XS, S (default), M, L, XL. Shapes: round, square. Labels short and in sentence case.
- May 2025 (Expressive):
  - Added the toggle (selection) variant; color styles became configurations.
  - Added round and square shapes with morphing on press and selection; added sizes.
  - Small buttons now use 16dp side padding (recommended, matching the new sizes) instead of 24dp (no longer recommended).
- From M2: new color mappings with dynamic color; icons share the label color; the neutral text button is no longer recommended; leading and trailing icons are 20dp; fully rounded corners; default height 40dp (M2 was 36dp with slight rounding).

## Buttons: specs
- Parts: container, label text, optional icon. (Per-size padding and height values are in the token modules.)
- Color mapping (other roles allowed if container and text keep 3:1, for example tertiary/on tertiary). Toggles use different colors from defaults, and there's no text-style toggle.
  - Elevated: default = surface container low container with primary content; toggle unselected = surface container low with primary; toggle selected = primary with on primary. Elevation 1 by default, 0 when disabled.
  - Filled: default = primary with on primary; toggle unselected = surface container with on surface variant; toggle selected = primary with on primary.
  - Tonal: default = secondary container with on secondary container; toggle unselected = the same; toggle selected = secondary with on secondary.
  - Outlined: default = outline variant border with on surface variant content; toggle unselected = the same; toggle selected = inverse surface with inverse on surface. The fill is invisible at rest, but state layers behave normally.
  - Text: primary content, no container at rest (state layers still apply).
- States: enabled, disabled, hovered, focused, pressed (plus selected and unselected for toggles).
- Shape morph:
  - On press, round and square buttons morph to the same squarer pressed shape.
  - Toggles change resting shape when selected: round becomes square (or square becomes round if the unselected shape is square).
- Corner radii:
  - Round: full at every size.
  - Square: XS 12, S 12, M 16, L 28, XL 28dp.
  - Pressed: XS 8, S 8, M 12, L 16, XL 16dp.
- XS and S buttons need targets of at least 48×48dp.

## Buttons: guidelines
- Buttons are for discrete actions in dialogs, modals, forms, cards, toolbars and button groups. Don't overuse them: move lower-priority actions to navigation rails, chips, links, icon buttons or overflow menus.
- Width fits the label by default, can stretch responsively, but never becomes narrower than the label.
- Emphasis order: elevated, filled, tonal, outlined, text. Inside button groups, give primary actions more emphasis through size, color or shape.
- Toggle buttons are for binary choices (save, favorite). They can change color, shape and label; use an outlined icon when unselected and a filled icon when selected (or heavier weight if no filled version exists); by default round becomes square when selected. Keep both labels a similar length.
- Label: the most important part. 1–3 words in sentence case; never truncated or wrapped (single line). Outlined and text styles rely on color to be recognized, so be careful next to chips or large text (outlined can look like a chip; consider filled or tonal).
- Container: text style shows its container only on hover, focus or press. Round = fully rounded; square = subtle radius that varies by size. Don't fix a width narrower than the label.
- Icon: leading side (left in LTR, right in RTL); clear meaning; never two icons; keep the icon and text aligned together (no awkward separate alignment).
- Styles:
  - Elevated = tonal plus a shadow; only for separation from visually busy backgrounds; sparingly (higher elevation means more emphasis; prefer filled for high emphasis).
  - Filled: most impact after the FAB; for important final actions (save, join, confirm); ideally one per page; may use tertiary colors.
  - Tonal (secondary colors): lower priority that still needs more than an outline (for example, Next in onboarding).
  - Outlined: medium emphasis, important but not primary; pairs with filled as the alternative. Use on simple backgrounds or gradients; on images, add a contrasting fill or use filled.
  - Text: lowest priority, especially among several options; on simple backgrounds; never underlined (use hyperlinked body text for links). Common in cards (keeps focus on content), snackbars and dialogs (aligned to the trailing edge; mirrored in RTL). The label must still look different from non-button text.
- Adaptive: position by screen size (for example, end-aligned below content on compact, start-aligned beside it on large). Keep icon and label grouped and centered as width changes. Constrain width or place beside other elements to avoid long, flat buttons. Buttons may move as containers adapt, but keep element order the same for screen readers and keyboard users.

## Buttons: accessibility
- Enabled buttons need 3:1 contrast against the background, measured on the container for elevated, filled and tonal styles, and on the label for outlined and text styles.
- Keep labels short. On Android they must fit within two lines at 200% text size; if truncated, give a one-tap way to see the full text.
- On web, use a modified motion curve when rapid repeated clicks are expected, so overlapping animations don't resonate.
- Tab moves to a button; Space or Enter activates it. The accessibility label matches the visible label (done, send, reply), with extra context if needed.
