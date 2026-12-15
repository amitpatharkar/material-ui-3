# Checkbox

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Checkbox
- Overview: use when several options in a list can be chosen (instead of switches or radios); labels should be easy to scan; selected items look more prominent. From M2: new colors, plus an indeterminate state and error states for unselected, selected and indeterminate.
- Specs:
  - Parts: container and check icon. Adjacent labels always use on surface (unchanged by state).
  - States: enabled, disabled, hovered, focused, pressed.
  - Container 18dp with 2dp corners; icon 18dp, centered; target 48dp; state layer 40dp.
- Guidelines:
  - Uses: choosing one or more options, lists with sub-selections, on/off on desktop, grouping similar options. Prefer checkboxes over switches for multiple related options (they imply relationship and take less space).
  - Choosing a control: checkbox = several related choices; radio = one choice; switch = standalone or more verbose settings.
  - On expanded screens, group related checkboxes in a contained region such as a side sheet.
  - Behavior: several can be checked. A parent checkbox checks or unchecks all children; if only some children are checked, the parent is indeterminate, and checking it checks all. Selection shows instantly; if used as an on/off control, the effect applies immediately.
- Accessibility:
  - Reachable and toggleable, with feedback per input. Selecting the text label also toggles the box. The parent has selected, unselected and indeterminate states.
  - Don't apply density by default (targets drop below 48×48 CSS px); offer opt-in density with controls that stay ≥ 48×48.
  - Keyboard: Tab to focus, Space to toggle. (The site's key table on this page appears to repeat the chip table.)
  - When the label is properly linked, screen readers read the label then the role; the accessibility label equals the visible label.
