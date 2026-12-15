# Navigation Bar

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Navigation bar: overview and specs
- For compact and medium windows. Holds 3–5 equally important destinations that stay the same on every screen.
- May 2025 (Expressive): the flexible navigation bar replaces the baseline bar. It's shorter, supports horizontal items on medium windows, and the active label color changed from on surface variant to secondary.
- From M2: renamed from "bottom navigation"; new colors; no shadow; taller; the active destination gets a contrasting pill-shaped indicator plus a filled icon.
- Item layout: vertical (icon above label) on compact; horizontal (icon beside label) on medium.
- Parts: container, icon, label, active indicator, optional small or large badge.
- Colors (flexible bar):
  - Container: surface container.
  - Active: secondary container indicator, on secondary container icon, secondary label.
  - Inactive: on surface variant icon and label.
  - Badge colors per badge specs.
- Baseline bar colors: surface container, on surface active label.
- States: enabled; hover 8%; focus 10%; press 10% state layer.
- Spans the full window width. Vertical items stretch equally to fill it; horizontal items keep a fixed width, with extra space added at the ends. (Dimensions are in token modules.)
- Baseline bar configurations: 3, 4 or 5 destinations.

## Navigation bar: guidelines
- 3–5 top-level destinations at the bottom of the window, each with an icon and label; one is always active. For mobile and tablet main pages only, not for single tasks (for example, viewing one email).
- More than five destinations → tabs for related in-page content, or a modal expanded navigation rail behind a menu icon. Fewer than three → tabs. Never remove labels; never scroll or reorder items. Use navigation for distinct pages and tabs for related content within a page.
- Container: at the bottom, full width, with a color fill; items centered. Vertical items on compact, horizontal (icon and text side by side inside the indicator) on medium, centered with outer margins; equal-width segments with padding from the edges.
- Icons: represent the page content. Filled when active, outlined when inactive (semibold if there's no filled version). Active and inactive icons need ≥ 3:1 against the container; avoid multiple or low-contrast colors.
- Active indicator: only on the current destination.
- Labels: required, 1–2 words, never wrapped, truncated or shrunk to fit.
- Badges: on the icon's upper right (small = an update; large = a count), overlapping the icon in both layouts.
- Placement: the FAB sits above the bar, right-aligned, never covering it. Dialogs, sheets, drawers or the keyboard may cover it temporarily during a flow, never permanently.
- Adaptive:
  - Compact: navigation bar or modal rail. Medium: bar or rail, depending on whether vertical or horizontal space matters more. Expanded and up: navigation rail.
  - Full window width; not for desktop (use a rail or tabs).
  - On medium, horizontal items stay centered with consistent spacing.
- Behavior:
  - Selecting another destination uses a top-level transition and either preserves its state (scroll, tab, inline search; good for frequent switching) or resets it. Choose per product.
  - Re-selecting the current destination scrolls to the top.
  - No swiping between destinations (swipe is for carousels or item actions).
  - Can hide on scroll down and reappear on scroll up, but never while a screen reader is active.
  - On selection the icon fills and the indicator expands from the icon's center along one axis.

## Navigation bar: accessibility
- Feedback: tap shows the indicator with a ripple and the icon fills and changes color; hover shows a reduced indicator; click ripples, fills and darkens.
- Larger text: the bar grows taller while keeping padding; wrapping is acceptable; full labels must stay visible up to 2× (beyond that, truncation is allowed).
- Focus starts on the first item; Tab moves between items; Space or Enter selects.
- Selected = filled icon plus bold label; unselected = outlined icon plus medium-weight label (heavier icon if there's no filled version).
- Labels match the destination name; make ambiguous ones more descriptive (for example, visible "Library" → "Music library"). On Android Views, a separate descriptive label isn't available and the role isn't announced.
