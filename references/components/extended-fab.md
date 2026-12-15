# Extended Fab

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Extended FAB: overview
- For the most common or important action when a text label is needed to understand it. Sizes: small 56dp, medium 80dp, large 96dp tall, matching FAB sizes for smooth transitions, with larger type.
- May 2025: the baseline extended FAB (56dp) and the surface extended FAB are no longer recommended; use the small extended FAB.
- From M2: new color mappings; same height as the FAB; boxier with a smaller radius (M2 was a pill with different height and elevation).

## Extended FAB: specs
- Parts: container, label text, icon.
- Colors: the same six pairs as the FAB (primary container is the default; secondary container, tertiary container, primary, secondary, tertiary); surface styles are deprecated. The state layer matches the icon color for non-default mappings.
- States: enabled; hovered (elevation 4); focused; pressed.
- 16dp margins around the extended FAB. (Per-size values are in the token module.)
- The baseline small replacement changes the label style from label large to title medium and reduces inner padding.
- Legacy baseline extended FAB: 56dp tall; dynamic width with an 80dp minimum; 16dp corner radius; 24dp icon; 16dp padding; available with or without an icon; primary container with a shadow and on primary container content.

## Extended FAB: guidelines
- More prominent than a FAB. Use it on long scrolling screens that need persistent access to one action (such as checkout), when a label clarifies the action, or for extra emphasis. The icon and label must clearly relate.
- One per screen (several compete); add other high-level actions as buttons elsewhere. Never use it as one option within a set of actions (use filled buttons instead).
- Size: large extended FAB can suit compact windows with a single prominent action; medium or large on larger breakpoints.
- Container: a rounded rectangle that hugs its content and grows with the text.
- Icon: optional (unlike the FAB), but never an icon without a label.
- Label: 1–2 words; allow for localization growth; never wrap or truncate (shorten instead, with an icon for context).
- Placement: floats above the UI and off bars. Not on toolbars (breaks layering), not in the upper half of a mobile screen, not on cards or in containers, and not alongside other floating components such as a floating toolbar (those pair with FABs, not extended FABs).
- Responsive: the FAB and extended FAB swap by available space (FAB in a collapsed rail, extended FAB in an expanded rail; collapse to FAB when space is tight). Mirror for RTL (icon on the right).
- Breakpoints: compact and medium = bottom, centered or trailing-aligned. Expanded and up = bottom-right in both LTR and RTL, or at the top of the expanded navigation rail.
- Behavior: expands on entry (enter/exit pattern); can container-transform into any surface; collapses to a FAB when scrolling down and expands when scrolling up. Going from FAB to extended FAB: the shape changes, the icon shifts to the leading side, and the label fades in.

## Extended FAB: accessibility
- Placement for screen readers: upper left on large web screens (for example, in the expanded rail); lower right on smaller windows. Easy to reach, and never covering another actionable element.
- Prioritize it in focus order (on mobile, after the app bar and navigation bar). The icon and label form one focus stop; no tooltip needed because the label is visible.
- Tab focuses it; Space or Enter activates it.
- Keep icon and label consistent with one purpose. The accessibility label must start with the same first word as the visible label (for example, visible "Create" → "Create a new invite").
