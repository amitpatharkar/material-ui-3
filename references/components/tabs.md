# Tabs

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Tabs: overview and specs
- Group content into helpful categories. Variants: primary and secondary. Can scroll horizontally for any number of tabs; tabs are peers placed side by side. From M2: new colors; icons and labels vertically centered.
- Primary tabs:
  - Parts: container, optional badge, optional icon, label, divider, active indicator.
  - Colors: surface container; active label, icon and indicator primary; inactive on surface variant; outline variant divider.
- Secondary tabs:
  - Parts: same, without icons.
  - Colors: surface; active label on surface; inactive on surface variant; outline variant divider; primary indicator.
- States: enabled, hover, focused, pressed, for active and inactive tabs.
- Measurements:
  - Tabs divide into equal sections with centered content. Container height 47dp (label only) or 63dp (icon and label), with the 1dp divider inside.
  - 24dp icon. Active indicator 3dp tall (primary) or 2dp (secondary), with rounded top corners (3,3,0,0) and at least 24dp long. The primary indicator is inset 2dp per side and fully rounded.
  - 8dp between an inline icon and text; 4dp between text and badge; a badge overlaps a stacked icon by 6dp.

## Tabs: guidelines
- Organize related content at the same hierarchy level, not sequential steps (use type and space for those). Labels short; icons optional.
- Primary tabs: at the top of the content pane under the app bar, for main content destinations. Secondary tabs: within content to add a lower level, placed below primary tabs; same function, simpler indicator. Use primary when only one set is needed.
- Container: full window width, equal tab sizes (when fixed), a divider on the bottom edge; content can scroll beneath it.
- Icons: simple and recognizable. Icon-only tabs only with universally understood icons. Don't mix icon+label tabs with label-only tabs.
- Labels: one row (a second line with truncation if necessary), clearly related to the title above. Scrollable tabs allow longer labels; each tab's width follows its label with consistent padding; offset the first scrollable tab 52dp from the leading edge to hint at more. Truncate only if unavoidable.
- Badges: on primary or secondary tabs, ≤ 4 characters including "+"; update or remove once the content is viewed.
- Active indicator: underline plus color change on text and icon.
- Tabs can attach to app bars, sit in a UI region, or nest in cards and sheets; they control the region below.
- Compact: fixed tab width set by the widest tab, with fluid margins, centered or leading-aligned; no more than four tabs (five or more feels cramped).
- Behavior:
  - One active tab; hover, focus and press states apply to both active and inactive.
  - Fixed tabs show all at once (quick switching, for example transport modes in maps): tap a tab or swipe the content area. Avoid other swipeable content there (maps, swipeable list items), or use a different gesture direction.
  - Scrollable tabs for sets that don't fit (touch browsing), keeping padding consistent.
  - While content scrolls, tabs either stay fixed at the top or scroll away and return on upward scroll. When attached to an app bar they move together as one unit (never slide behind it).

## Tabs: accessibility
- Assistive tech must be able to act or navigate, reach off-screen tabs, and keep access to primary actions when scrolled.
- Feedback: tap ripple, and the indicator slides into place; hover state; click ripple; focus indicator on Tab.
- Scrollable tabs: swipe, or arrow/Tab through them. Never loop infinitely (it traps linear screen reader navigation). Select with tap or Space/Enter. Horizontal scrolling is acceptable here because tabs must widen to fit labels.
- Don't apply density by default (48×48 CSS px; opt-in density with ≥ 48×48 controls).
- Arrows or Tab move focus through tabs (starting at the first); Space or Enter only activates, never navigates.
- When text is missing or ambiguous (icon-only tabs), give a descriptive label (for example, a video camera icon → "video format media content").
