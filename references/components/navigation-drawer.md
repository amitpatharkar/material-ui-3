# Navigation Drawer

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Navigation drawer (no longer recommended in Expressive; use the expanded navigation rail)
- Overview: standard drawers on expanded, large and extra-large windows; modal drawers on compact and medium. Open or closed by default. Put frequent destinations at the top and group related ones. From M2: new colors, two distinct variants, rounded corners on the ending edge, new selected-state color and shape.
- Specs:
  - Parts: container, headline, icons, labels, active indicator, badge label, scrim (modal), dividers.
  - Colors: surface container low container; on surface variant inactive text and icons; secondary container indicator with on secondary container active text and icon; scrim.
  - States: enabled, hovered, focused, pressed.
  - Measurements (standard and modal): full height; 360dp wide; standard corners 0/16/16/0dp (rounded on the ending side); 24dp icons; active indicator 336×56dp, fully rounded (28dp); start-aligned labels; 28dp side padding; 12dp indicator padding; 0dp between items.

## Navigation drawer (deprecated): guidelines and accessibility
- Gives access to destinations and app functions (for example, switching accounts); permanent or toggled by a menu icon; one destination always active. Suited to 5+ top-level destinations, 2+ hierarchy levels, quick jumps between unrelated destinations, or replacing rail or bar on large screens.
- Don't combine with other primary navigation (pick a bar for compact, a rail for medium and expanded, a standard drawer for expanded and up).
- Standard drawer: beside content on expanded and larger; permanently visible (frequent switching) or toggled by a menu icon (content focus). Modal drawer: a scrim blocks content without affecting the grid; any breakpoint but mainly compact and medium. It's opened from outside (menu icon) and closed by choosing an item, tapping the scrim, or swiping toward its edge.
- Anatomy: essentially a list inside a side sheet on the start edge (left in LTR, right in RTL), with optional headers, section-label subheads, and full-width dividers between groups (never between single items). The active indicator is a background shape. Items have required labels (concise; truncate if needed but never wrap or shrink) and optional icons placed before the text, used for all items or none, with conventional symbols where they exist.
- Responsive:
  - Swap components with a transition (for example, rail → drawer when rotating to landscape).
  - Compact: modal drawer or swap to a navigation bar (on web below 320 CSS px, use a bar).
  - Medium and expanded: modal drawer alone or with a rail (it may repeat rail destinations if hierarchy levels are visually separated); a standard drawer in single-pane expanded layouts.
  - Large and extra-large web: a standard drawer, or a rail that opens a modal drawer.
- Behavior: scrolls independently (body stays still). Dismissible standard drawers suit content-first layouts or rarely switched destinations (menu icon toggles); permanent drawers can't be closed. Enters and exits with an enter/exit transition.
- Accessibility:
  - Tap shows the indicator with a ripple; the icon fills and darkens. Hover shows a hover indicator. Click ripples; the icon fills and darkens in light theme or lightens in dark.
  - Focus starts on the first destination; arrows move between destinations; Space or Enter selects and moves focus to the newly opened section. Tapping the scrim closes the modal drawer.
  - Selected = filled icon. Labels match destination names (clarify ambiguous ones, for example "Recents" → "Recent images"); Android Views can't add descriptive labels.
