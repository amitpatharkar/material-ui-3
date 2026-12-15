# Chips

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Chips: overview
- Chips enter information or filter content.
  - Expressive variants: filter and input.
  - Baseline variants: filter, input, assist, suggestion.
  - An elevated configuration adds separation. ("Expressive" is called "vibrant" in Compose code.)
- Aug 2026 (Expressive):
  - Filter and input chips: 12dp corners when unselected, fully rounded when selected.
  - People chips: fully rounded in both states.
  - Assist and suggestion chips: replace with extra-small buttons (square, outlined or elevated).
  - Icon color: filter, assist and suggestion icons use on surface variant (not primary).
  - Label color: assist and suggestion labels use on surface variant (not on surface).
  - Only filter and input chips exist in expressive.
- Aug 2024: the stroke changed from outline to outline variant (softer, to separate chips from buttons visually).
- M2 → M3 baseline: new colors; rounded-rectangle shape. M2's action chips split into assist and suggestion; M2's choice chips became a subset of filter chips.
- People chips: the smallest representation of a person, carrying their info and actions.

## Chips: specs
- Configurations:
  - Filter chips: outlined or elevated.
  - Input chips: default or avatar. The avatar configuration rounds the corners and adds a leading image; use it for people chips.
- Parts (filter/input): container, label, leading icon, trailing icon.
- Colors (filter/input, expressive):
  - Unselected: outline variant border; on surface variant text and icons; optional surface container low fill instead of an outline.
  - Selected: secondary container with on secondary container.
- States (selected and unselected): enabled, disabled, hovered, focused, pressed, dragged.
- Multi-action chips: each target is at least 48×48dp.
  - Filter chip: the left target selects; the right target opens a menu of more filter options.
  - Input chip: the left target selects (ready to edit or move); the right remove icon deletes.
- Measurements:
  - Filter chip: gaps 8dp → 4dp in expressive; side padding with icon 8 → 4dp; corner radius 8 → 12dp.
  - Input chip: avatar right padding 8 → 4dp; gaps 8 → 4dp; corner radius 8 → 12dp (people chips fully rounded).
- Baseline assist and suggestion chips (deprecated):
  - Parts: container, label, leading icon.
  - Size: 32dp tall; 8dp corners; 18dp icon; label centered vertically and start-aligned; 16dp side padding without an icon, 8dp with one; 8dp between elements.
  - Colors: optional surface container low fill or an outline variant border. Assist uses on surface text with a primary icon. Suggestion uses on surface variant.
  - Baseline input and filter chips use secondary container when selected; baseline input chips use primary for some icons.

## Chips: guidelines
- Chips help people enter information, select, or filter, making the current task faster. Use buttons for primary choices (starting or ending tasks); use chips for secondary choices (refining, extra options).
- Choosing by purpose and source: actions → assist; filtering → filter; product-generated content → suggestion; person-generated content → input. Expressive keeps only filter and input.
- Filter chips:
  - Tags or descriptive nouns that narrow content. A good alternative to button groups or checkboxes when viewing lists or results. An optional leading checkmark makes selection clearer. Phrase them as categories to include, not negatives (avoid "exclude images").
  - Multi-select by default, or single-select (choosing one clears the others), but all chip sets on a page share one behavior. Suggestions may update as filters are chosen.
  - Combined with a menu, a filter chip opens a limited list of options; on compact windows the whole chip should open the menu (small targets otherwise).
  - Often under a search field; many filters can be organized in a side sheet. Never a single filter chip alone.
- Input chips:
  - Turn typed input into chips (usually in text or search fields), for example email addresses. Editable when selected.
  - Backspace with the caret just after a chip selects it; a second Backspace deletes it.
  - Several per field; they can be reordered or dragged to other fields; can expand via container transform to show details (for example, contact info); can act as flexible custom filters.
- Expressive: replace single-action assist and suggestion chips with XS buttons; keep multi-action filter and input chips.
- Trailing icon: required on input chips (remove); optional on filter chips (open a menu or remove). Needs a 48×48 target that doesn't interfere with the main action. Multi-action chips are at least 88dp wide so both targets fit.
- Leading element (optional): icon (18dp), logo, or circular image (24dp); use system icons to identify categories.
- Elevation: elevated configuration only over images or dynamic backgrounds; outlined directly on the page. Show press with ripple, not elevation.
- Labels: 20 characters or fewer (chips often scroll); drop articles to save space.
- Placement: used in sets with 8dp between chips and 48dp targets. Scroll horizontally when space is tight, otherwise wrap to new lines; truncate labels that can't fit. In text fields, overflowing chips behave like text (unfocused fields show the start; tapping jumps to the end with caret and keyboard).
- RTL: the trailing icon stays at the end side (left in RTL).
- Baseline assist chips: smart or automated contextual actions, even across apps, appearing dynamically (for example, opening a calendar event). Verb labels ("get", "add") that can update (save → saved), showing progress and confirmation. They can turn into modals or full screens. Placed after primary content (below a card, or at the bottom).
- Baseline suggestion chips: dynamically generated suggestions (quick replies, search starters), worded as nouns or short phrases, ideally ≤ 20 characters.

## Chips: accessibility
- People must be able to reach, activate and act on chips. Labels need ≥ 3:1 contrast against the background.
- When chips don't fit on one row, give a way to see them all without scrolling:
  - Reflow: a leading button expands the set downward, pushing content below.
  - Menu: a leading button lists every category in a menu, so content doesn't move.
- Don't apply density by default (48×48 CSS px targets; opt-in density with ≥ 48×48 controls).
- Keyboard: Tab to an enabled chip or chip set; arrows move between chips; Space or Enter activates, selects or deselects; Backspace or Delete removes a focused input chip (or focus its trailing close icon). In single-select sets, choosing one clears the others; in multi-select sets, chips are focused and selected one at a time.
- Labels: the chip's text; extra actions (remove) are labeled separately. Role is button, except single-select chips, which use radio button.
- Interactivity must be shown by a secondary indicator (for low vision and cognitive needs): an introductory label ("Select type"), page context ("Filter results"), an outline-colored border (not outline variant) for ≥ 3:1, or an action-style label or leading icon.
