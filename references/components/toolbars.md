# Toolbars

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Toolbars: overview
- Expressive variants: docked toolbar and floating toolbar; a vibrant color style adds emphasis. They hold buttons, icon buttons, text fields and more; can pair with FABs; never shown together with a navigation bar.
- Expressive changes:
  - Docked toolbar replaces the bottom app bar (now not recommended): shorter, standard or vibrant colors, more layout and element options.
  - Floating toolbar is new: horizontal or vertical, standard or vibrant, holds many elements, can pair with a FAB.
- From M2 (bottom app bar): new colors; no shadow (M2 had 8dp elevation); taller container; the FAB moved inside the container.

## Toolbars: specs
- Variants: docked, floating, and the deprecated bottom app bar. In Compose the floating toolbar is a separate component.
- Configurations:
  - Color: standard (default) or vibrant.
  - Floating layout: horizontal (default) or vertical.
  - With FAB: fully supported in Compose; elsewhere, components are added separately.
- Anatomy: a container with configurable slots (most often icon buttons, buttons, text fields).
- Colors:
  - Standard: surface container; filled buttons primary with on primary; toggle tonal buttons secondary container with on secondary container; standard buttons primary.
  - Vibrant: primary container; filled buttons primary with on primary; toggle tonal buttons surface container with on surface; standard buttons on primary container.
- Measurements: 64dp tall by default, centered content, equal spacing between items, at least 16dp outer padding. Docked layouts can be configured (left/right aligned, centered with 8dp gaps, or leading/middle/trailing groups). (Floating toolbar dimensions are in token modules.)
- Bottom app bar (baseline): surface container; layouts are icon buttons with or without a FAB.

## Toolbars: guidelines
- Toolbars hold actions for the current page and can show more actions in bigger windows.
  - Docked toolbar: full window width; for global actions that stay the same across pages.
  - Floating toolbar: sits above content; for contextual, page-specific actions.
  - Actions that don't fit go into a menu.
- Color styles:
  - Standard: low emphasis; keeps attention on content.
  - Vibrant: high emphasis; draws attention to the controls or signals a temporary mode such as editing.
  - Other color roles can be tried for more or less emphasis.
- Toolbars vs navigation bar:
  - Both sit at the bottom, so never show them together. Use the navigation bar on primary pages and a toolbar on deeper pages that have actions.
  - A floating toolbar can act like tabs between related subpages (local navigation). Avoid combining a navigation bar with a toolbar that also navigates.
- Docked container:
  - Straight corners (rounding suggests it expands).
  - At least 16dp padding at each end; 32dp between items is only the default; every item has a ≥ 48×48 target; don't overload it with controls.
- Floating container:
  - Must be fully visible on screen, never past the window or pane edge; show the essentials and move the rest to overflow.
  - Elevated by default; elevation can be removed over a visually distinct background.
- Slots can hold buttons, icon buttons, images, text fields or custom components.
  - Icon buttons give an even hierarchy. Emphasize only one action, by color style (filled, tonal, standard), custom color roles, wide or narrow widths, or a paired FAB. Never emphasize several at once (for example, a bold button and a FAB).
  - Keep the control types consistent.
  - No square icon buttons in floating toolbars (they clash with the fully rounded container); they're fine in docked toolbars.
- Floating toolbar + FAB: the FAB holds the single highest-priority action, or complements the toolbar.
- Position:
  - Docked: bottom only, and not when other bottom elements (such as a navigation bar) are present.
  - Floating horizontal: at least 16dp from the window edges.
  - Floating vertical (larger windows): at least 24dp margin; use narrow or default icon buttons, not wide. Place it on the edge opposite the navigation rail, and use the rail's centered configuration.
- Adaptive:
  - Docked: always 100% width. Evenly spaced on compact. On medium and up, center everything or center a key action with the others pushed to the edges (easier reach on tablets). On web and large screens it can be rounded and placed elsewhere, with dividers to organize many items; shrink height and use XS buttons only if vertical space is tight.
  - Floating: only as big as its items need, up to the 16dp margins; overflow in the trailing slot; reveal more actions as the window grows; width can be capped. Avoid vertical floating toolbars on compact (they cover content) unless the screen is simple with few controls.
  - Large screens may use several toolbars on opposite edges grouping similar actions (for example, undo/redo in one, editing tools in another), styled differently for hierarchy. Compact uses only one.
  - Trailing actions collapse into overflow on smaller breakpoints.
  - RTL: mirror icons and text direction, and flip the action order when order matters (for example, "Next" stays on the trailing edge).
- Behavior on scroll:
  - Docked: stays, or animates off screen.
  - Floating: stays, animates off, or collapses to a single high-emphasis action (in Compose, to a FAB or key action).
  - Never collapse and slide away at the same time.

## Toolbars: accessibility
- Assistive tech must be able to reach and activate every action, pick a destination from a menu, use a back button, and keep access to controls while content is scrolled or the toolbar is collapsed.
- The container itself has no interactions; its child elements do (ripple on tap or click, hover state).
- Focus starts on the first interactive element. Tab or arrow keys move between elements; Space or Enter activates.
- On web, give the container the `toolbar` role; on mobile a generic container is fine. Each child follows its own accessibility guidance.
