# Navigation Rail

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Navigation rail: overview and specs
- For medium, expanded, large and extra-large windows. 3–7 destinations plus an optional FAB, always in the same place on every screen. Collapsed and expanded rails can transition into each other on any device (even phones in portrait).
- May 2025 (Expressive):
  - The baseline rail is no longer recommended. The new collapsed rail replaces it; the new expanded rail replaces the navigation drawer.
  - Expanded rail modality: non-modal (standard) or modal. Expanded behavior: collapse into the collapsed rail, or hide entirely when collapsed.
  - The active label on vertical items changed from on surface variant to secondary.
- From M2: predictive back; new colors; pill-shaped active indicator (M2 relied on icon color, weight and fill).
- Parts: container, optional menu button, optional FAB or extended FAB, icons, active indicator, labels, optional small or large badges.
- Colors:
  - Container: surface container (optional).
  - Active: secondary container indicator, on secondary container icon; label secondary on vertical items, on secondary container on horizontal ones.
  - Inactive: on surface variant.
  - Badges: error with on error.
- States: enabled, hovered, focused, pressed. An item's target always spans the full rail width, even when its container hugs the content.
- Common layouts: 3 items alone, or with a menu button, a FAB, or both. (Dimensions are in token modules.)
- Baseline rail (deprecated): same parts, on surface active label, states for active and inactive destinations. Configurations: with menu, with FAB, with menu and FAB but no labels, or with labels on all destinations.

## Navigation rail: guidelines
- A vertical strip with navigation items, an optional menu button and an optional FAB. Collapsed and expanded rails transform into each other via the menu button.
  - Collapsed: along the leading edge, 3–7 items, never hidden. Medium to extra-large (on medium with few destinations a navigation bar may fit better; compact always uses a bar). It should be the only visible navigation element.
  - Expanded: opens from a menu icon and can reveal secondary destinations.
    - Standard: sits beside content; for large windows with plenty of room.
    - Modal: overlays content; for dense layouts or many destinations.
    - Can be expanded by default on large screens, or opened over content on small ones. In immersive experiences the expanded rail may be fully hidden until the menu icon is pressed.
- Container: on the leading edge (left in LTR, right in RTL). The fill can be removed if every item keeps ≥ 3:1 contrast. Always vertical; never horizontal (use a navigation bar for that).
- Items align as a group to the top or center (center on tablets for reach); the menu button and FAB always sit at the top.
- Menu button: toggles collapsed/expanded and changes its icon to show it can collapse.
- FAB: anchored at the top above destinations, at resting elevation 0 inside the rail; not below the items. A logo can sit at the top but must not look like a button, and never acts as the expand control.
- Active indicator: only on the current page. In the expanded rail it hugs the label; it can be overridden to fill the width (drawer-like). Targets always span the full width.
- Icons: represent their page; when selected they fill, change color, and get the indicator.
- Labels: required, ideally one word. If necessary, break between words or hyphenate onto two lines. Never truncate, use ellipses, or shrink the type.
- Badges: on the icon's top right in the collapsed rail; beside the label in the expanded rail.
- Optional vertical divider on the edge facing content.
- Placement: outside all panes on the leading edge, never inside body content. When hidden, content can fill the space as long as the menu icon stays reachable. Tabs can add a second navigation layer.
- Adaptive:
  - Becomes a navigation bar on small screens; never show both at once.
  - Compact: navigation bar, not a standard rail. Medium: rail, especially when persistent vertical navigation matters more than vertical content space. Expanded and up: rail (standard or modal, depending on horizontal space and number of destinations). More than five destinations → consider a modal expanded rail.
  - Expanding the rail resizes page content automatically; the FAB becomes an extended FAB; extra destinations appear. A standard expanded rail suits lower-priority secondary destinations.
- Behavior:
  - Destinations stay fixed while content scrolls vertically. With horizontal scrolling, the rail may scroll away or stay fixed; distinguish it with a divider, fill change, or elevation level 1.
  - Selection uses a top-level transition; the icon fills and the indicator expands from the icon center.
  - Predictive back applies only to the modal expanded rail (it slides off the edge while previewing the previous screen).

## Navigation rail: accessibility
- Feedback: tapping shows the indicator with a ripple, the icon fills, and icon and text change color; hover shows a hover state. The expanded rail's targets span the full width even though the indicator hugs content.
- Active = filled icon, inactive = outlined (semibold if there's no filled version). Use default colors and never more than two destination colors or low-contrast colors.
- Text scaling: items grow taller with default padding; wrapping is fine; full labels visible up to 2× (truncation allowed beyond).
- Focus starts on the first interactive item (menu, FAB, or first destination); Tab moves from the FAB or menu to the items; Tab or arrows move between items; Space or Enter selects.
- Labels match the visible text; clarify ambiguous ones (for example, "Recent" → "Recent images"). Android Views can't add a descriptive label and doesn't announce the role.
