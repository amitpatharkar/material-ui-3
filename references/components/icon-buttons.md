# Icon Buttons

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Icon buttons: overview
- Must use a system icon with a clear meaning. Two variants: default and toggle. Configurable color, size, width and shape. On web, show a hover tooltip describing the action. Toggles use an outlined icon when unselected and a filled one when selected.
- May 2025:
  - Color styles became configurations (filled, tonal, outlined, standard).
  - Round and square shapes with morphing on press and selection.
  - Sizes XS, S (default), M, L, XL; widths narrow, default, wide.
  - Icon buttons interact with each other inside button groups.
  - Availability: Flutter, Compose and MDC-Android (with Expressive), web (Expressive not yet available).
- From M2: new color mappings. What M2 called "toggle buttons" are now icon buttons with default and toggle variants.

## Icon buttons: specs
- Parts: icon, container. Configurations: 5 sizes, 2 shapes, 4 color styles (filled default, tonal, outlined, standard), 3 widths (narrow and wide are new in Expressive).
- Color (any roles allowed if container and icon keep 3:1):
  - Filled: default primary with on primary; toggle unselected surface container with on surface variant; toggle selected primary with on primary.
  - Tonal: default and unselected secondary container with on secondary container; selected secondary with on secondary.
  - Outlined: default and unselected outline variant border with on surface variant icon; selected inverse surface with inverse on surface.
  - Standard (no container at rest): default and unselected on surface variant icon; selected primary icon.
- State layers: hover 8%; focus, press and disabled 10% (disabled also uses different base colors).
- Shape morph: pressing makes round and square buttons equally squarer. Toggles go round → square when selected (or square → round).
- Corner radii: round = full; square = XS 12, S 12, M 16, L 28, XL 28dp; pressed = XS 8, S 8, M 12, L 16, XL 16dp.
- XS and S icon buttons need 48×48dp targets in every width. (Exact icon and container sizes per size and width are in the token module.) The old filled, tonal and outlined icon button token sets are deprecated in favor of the new sets.

## Icon buttons: guidelines
- For common actions. Default icon buttons can open other elements (menu, search); toggle icon buttons are for binary states (favorite, bookmark). They can sit on backgrounds or inside cards, app bars and toolbars, and several can go in a standard button group for interactive motion.
- Emphasis order: filled (highest; key actions such as download or delete; use sparingly), tonal (middle; secondary actions beside a high-emphasis one, for example raise hand next to end call), outlined (medium; not the main focus, for example browsing card sets), standard (lowest; also good on colorful surfaces). Use a container style when separation from the background is needed, and color styles to make the primary action clear.
- Sizes: XS 32dp, S 40dp (default), M 56dp, L 96dp, XL 136dp. Widths: narrow, default, wide. Use size and color to make the main action most prominent (start/stop, play/pause); equally important buttons should be the same size.
- Icon:
  - Clear meaning. Default icon buttons use filled icons; toggles use outlined when unselected and filled when selected.
  - Accessibility rule: selection must be shown by at least two properties, not color alone. If there's no filled glyph, raise the weight to semibold (bold if that's not enough). This doesn't apply to default buttons.
- Container: adds contrast and hierarchy where separation is needed (for example, over images).
- Placement: common, easily understood actions; only a few at once. In dense layouts, group popular actions in a toolbar or button group.
- Behavior: the hover tooltip describes the action, not the icon name. Use toggles only for things that can be selected (never for an overflow button); selected icons fill (or go semibold), and in groups the selected button changes shape.

## Icon buttons: accessibility
- People must understand the icon's meaning, reach and activate it, and get a tooltip where applicable. The icon needs ≥ 3:1 contrast with its surface.
- Tab focuses enabled icon buttons; Space or Enter activates them.
- Labels describe the action ("add to favorites", "send message"), not the glyph.
- Targets ≥ 48dp even when nested inside other components. Never apply density by default (it pushes targets below 48×48 CSS px); offer density as an opt-in, with the density controls themselves at ≥ 48×48.
- On web, show a tooltip containing the accessibility label.
