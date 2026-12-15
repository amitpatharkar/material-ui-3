# Radio Button

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Radio button
- Overview: one choice from a list (not switches); scannable labels; selected looks more prominent. New colors in M3.
- Specs:
  - Colors: primary when selected, on surface variant when unselected; adjacent label always on surface.
  - States: enabled, hover, focus, pressed, disabled.
  - Icon 20dp; state layer 40dp; target 48dp.
- Guidelines:
  - For single selection while showing every option. Never nest radios or allow multiple selection (use checkboxes).
  - Best for five or fewer options; when space is tight consider a dropdown menu (costs extra taps and thought).
  - Every radio has its own adjacent label.
  - Stack vertically, avoid horizontal lists, and normally pre-select one option.
  - Tapping the icon or the label selects. Takes effect immediately unless inside a dialog or page that must be saved.
- Accessibility:
  - A group may start with one or none selected; once chosen it can't be cleared, so provide an explicit "not applicable"/"none" option or a separate clear action. The label is also clickable.
  - Don't apply density by default (keep 48×48 CSS px; opt-in density with ≥ 48×48 controls).
  - Keyboard: Tab enters the group at the selected radio (or the first if none); Shift+Tab enters at the selected radio (or the last if none); arrows move and select, wrapping around; Space selects the focused radio.
  - The group label = the category title, with role radio group; each radio's label = its visible text.
