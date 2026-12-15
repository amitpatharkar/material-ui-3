# Layout: adaptive design, scaffold, grids, breakpoints, canonical layouts

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Layout: overview (updated May 2026)
- Layout organizes elements, signals hierarchy, highlights key actions. Adapt to the compact, medium, expanded, large and extra-large breakpoints (formerly "window size classes"). Start from canonical layouts, support LTR and RTL, and keep arrangement, sizing and spacing consistent. The guidance is implemented on Android and applies to web.
- New in May 2026:
  - A layout scaffold for building adaptive layouts.
  - Adaptive guidance for mobile, desktop and spatial devices.
  - Updated canonical examples and spacing system.
  - Renames: window size classes → breakpoints; responsive layout → adaptive design.
- Terms:
  - Adaptive design: the UI responds to preferences, device, state and breakpoints.
  - Bars: frame the page and hold the app bar and bottom navigation bar.
  - Bidirectionality: support for RTL display.
  - Breakpoints: opinionated window widths where the layout changes.
  - Column: a vertical block of content within a pane.
  - Drag handle: resizes panes.
  - Fold: a hinge or flexible area on foldables.
  - Gap: space between elements inside a container.
  - Margin: space between the screen edge and content.
  - Multi-window mode: several apps share the screen.
  - Pane: a container within the app; fixed, flexible, floating or semi-permanent.
  - Rails: perimeter space around panes for navigation rails, toolbars and pane controls.
  - RTL languages: for example Arabic, Hebrew and Farsi; used by more than 2 billion people.
  - Rulers: global alignment lines.
  - Safety region: space reserved for system UI such as the status bar or gesture bar.
  - Scaffold: the standard structure that assembles key screen components.
  - Spacer: the space between two panes on a foldable.

## Adaptive design
- Responsive design stretches one layout to any screen; adaptive design tailors the product for each context. Structure, components and whole layouts adapt to people (preferences and settings), devices (watch, phone, foldable, tablet, desktop, XR) and usage (resizing, rotating, switching devices).
- There are three experience types: mobile, desktop and spatial. Start with mobile and scale up. Design for touch, pointer and keyboard on every device.
- Mobile (phones, foldables, tablets) has three window modes: full-screen (the default), split-screen (common on tablets and foldables) and bubbles (floating windows for multitasking).
- Desktop uses free-form, split and floating windows. A tablet with a keyboard and mouse, or a phone connected to a monitor, can become a desktop environment.
- Spatial (XR) offers many free-form windows. In immersive modes such as Android XR full space, components sit freely in 3D; for example, a navigation rail becomes an orbiter beside the main pane.
- Panes are the building blocks of a layout; each pane is one destination (for example, a message list and a conversation thread).
  - Adaptive strategies: show and hide, levitate, reflow.
  - Arrangements: co-planar (side by side), floating (above others, like a dialog), docked (above others with one edge running off the screen, like a bottom sheet).
  - Compose Navigation 3 can show several destinations at once.
- Components adapt in three ways:
  - Resizing: they hug their content or span the container, keeping left or right alignment.
  - Showing and hiding: they reveal more as space grows (for example, list items show descriptions on a tablet).
  - Presentation changes: orientation, color, type, shape, or configuration (for example, FAB ↔ extended FAB, or the navigation rail expanding automatically in wide windows).

## Parts of layout
- Windows frame the app. Multi-window shows several apps; desktop windows move and resize freely.
- The grid is the foundation: group information into columns, space consistently, create focal points, and align bars, rails and panes. Column count, width and spacing change by breakpoint.
- Bars frame the main content, hold the app bar or navigation bar, and can span one or more panes. The top app bar describes the screen and has 1–2 essential actions (such as search or back).
- Rails are the next layer: perimeter space around panes, or floating above them. They hold the navigation rail, toolbars, chat input, FAB and other primary controls (a toolbar on mobile, a navigation rail on desktop).
- Panes hold all content. A layout has 1–3 panes whose widths adapt to the breakpoint and the language direction; in RTL, navigation moves to the right. Showing several panes at once improves efficiency.
- Containment:
  - Implicit grouping: panes blend with the background, which shows they're related.
  - Explicit grouping: distinct colors or outlines separate the panes.
  - Use color for emphasis and close spacing to group related content.
  - In XR, panes have container colors that contrast with passthrough.
- Drag handles resize flexible panes, or fully collapse and expand fixed panes (switching between one and two panes).
- Rulers are global alignment lines that keep margins and placement consistent (implemented in Compose).

## Scaffold overview
- The scaffold structures every adaptive layout into bars (frame navigation), rails (perimeter for navigation, toolbars) and panes (primary content that adapts to breakpoints), plus the safety region reserved for system UI.

## Scaffold: bars
- Bars frame the screen, usually holding the top app bar or bottom navigation bar, spanning one pane or the whole window. Mobile: navigation bar at the bottom; web: app bar at the top.
- App bar: title plus 1–2 key actions (search, back), outside the top safety region.
- Navigation bar: switches between 3–5 primary views at compact/medium, above the bottom safety region.
- Safety regions (top and bottom edges on compact) hold system UI — never primary content.

## Scaffold: panes
- 1–3 visible panes depending on breakpoint and product. Recommended totals: compact 1; medium 1 (2 possible); expanded 2 (1); large 2 (1); extra-large 2 (1 or 3).
- Fixed panes keep width; flexible panes grow/shrink; every layout needs at least one flexible pane. Panes are permanent or temporary (dismissible, affecting others).
- Single pane: one flexible pane, any breakpoint, recommended for compact and medium.
- Two panes:
  - Split-pane keeps the spacer visually centered (good for foldables/dynamic layouts); a navigation rail or drawer only shrinks one pane — navigation + first pane = 50% of window; with a navigation bar or no navigation, each pane is 50%.
  - Fixed + flexible: common at expanded/large/extra-large; any order; fixed pane often temporary (side sheet, light lists).
- Three panes: only at extra-large, using a standard side sheet as the third pane; the expanded rail can stay, collapse, or hide; never more than three. Fixed panes recommended 412dp at that size; side sheets default max 400dp.
- Resizing with drag handles: split-pane panes adjust freely or snap; fixed-and-flexible handle fully collapses/expands the fixed pane; selecting the handle (tap, double tap, long press) toggles sizes. At expanded+, custom snap widths recommended 360dp and 412dp.
- Persistent resizing (default for most resizable layouts) remembers width across app restarts and breakpoint changes (a collapsed layout stays collapsed). Temporary resizing (mainly supporting-pane layouts) resets to default on reopen.
- Display modes: co-planar (persistent utilities like tool panels sit beside content), floating (temporary tasks like dialogs, at any breakpoint), docked (pinned to an edge, e.g., bottom sheet).
- Adaptation strategies:
  - Show and hide panes as size/orientation change.
  - Levitate: panes float or dock relative to triggers. Floating panes sit above content, may be draggable/resizable (with accessible controls); on large screens floating is default and scrim optional. Docked panes (usually bottom) can become floating or co-planar at medium/expanded; on large screens prefer co-planar.
  - Reflow: reorganize (supporting pane moves below primary in portrait; stack vertically when width is short).
- XR spatial panels need clear containment against any background; content inside an explicitly contained pane may group implicitly.
- Accessibility: co-planar focus order matches visual order. Modal floating panes block what's behind, receive focus on open and return it to the trigger on close (if auto-opened, on close focus goes to the next logical element), and dismiss when people interact behind them. Non-modal floating panes allow interaction elsewhere, focus moves in and out, and they sit in logical reading order. Docked panes follow the same rules, with focus order matching visual arrangement.

## Scaffold: rails
- Rails fill the space around panes, or float above them, next to the bars. Examples: a toolbar above the navigation bar; a navigation rail and a companion rail on the leading and trailing sides of large windows.
- Compact: the top and bottom rail regions hold screen-specific primary controls (toolbars, which may float, chat inputs, FABs).
- Larger screens add side rails:
  - Leading side: the navigation rail (expanded at large sizes).
  - Trailing side: supporting controls or a vertical toolbar that act on pane content.
- XR: rail components become orbiters that float outside the content area.

## Grids and spacing: overview (May 2026 update)
- Grids give a consistent base across breakpoints; spacing groups information and directs attention; density helps in data-heavy views. New: using grids and rulers across devices, and expressive spacing.

## Grids
- Rails and panes are placed on the grid. Grid structure and spacing values can express a product's personality.
- Order:
  1. Columns: count, width and spacing grow with breakpoint (few columns on compact for focus; more when, for example, a foldable unfolds).
  2. Bars and rails nearest the usable screen edges (navigation bar or rail, toolbars, app bars).
  3. Panes in the main region (primary and supporting; see canonical layouts).
- Rulers (global alignment lines):
  - Bar and safety rulers: reserve system UI space (status bar, gesture navigation) so actionable content like app bars isn't covered.
  - Title ruler: aligns app-bar titles, icons and controls.
  - Content rulers: the first one anchors major blocks (hero images, headlines, primary components); secondary rulers mark where supporting text and actions start. Aligning to them builds hierarchy and rhythm.
  - Margin rulers can move narrower or wider for more or less negative space and expressive moments; different components can use different margins (for example, a full-bleed photo grid with search at a wider margin).

## Spacing
- Spacing groups content, directs attention and sets personality: dense feels serious and focused, spacious feels calm and open. The spacing system adapts to breakpoints and density, and desktop can be more generous than mobile.
- Grouping:
  - Explicit: outlines, dividers or shadows enclose related items, which can also signal interactivity (list items between dividers, a card holding an image and caption).
  - Implicit: proximity and surrounding open space (a caption under an image, tight carousel items with space around the set).
- Directing attention:
  - Rhythm: consistent spacing between related items (for example, equal horizontal gaps between cards of varying height).
  - Similarity: like elements share spacing and size, and leading elements (thumbnails, avatars, icons) stay aligned and uniform.
  - Proximity: put actions near the content they affect.
  - Continuity: put related elements in one container, row or column (a chip row reads as one control).
- Expression: give the most important content generous space and the brightest surfaces; keep focal points (carousels, categories, titles) in consistent positions; use negative space to give emphasis.

## Density
- Information density means how much content is visible. Default targets are ≥ 48×48 CSS px. People may change density if the controls are accessible. Not every layout needs it.
- Two approaches, which can be combined:
  - Layout density: change margins, spacers and padding. Good for data-heavy products (news, finance, dashboards, tables, lists, long forms).
  - Component scaling: change component dimensions.
  - Lower density suits aesthetic, focused or easy-to-navigate products.
- Density preference may differ by device. Don't change it automatically with breakpoint or orientation; only the person changes it.
- Component density scale:
  - 0 is the default; negative steps (−1, −2, −3) are denser, typically 4dp less vertical padding or height per step.
  - Keep grouped elements centered in the container; text size stays the same (for example, a text field keeps a 20dp label-to-input spacing, centered).
  - Don't densify focused tasks (menus) or change-alerting components (snackbars, dialogs).
- Never apply dense scaling by default. People opt in, and the density settings controls stay at default size (48×48) so it can be reverted. Keep interactive targets ≥ 48×48dp even when the visible icon is smaller.
- Pixel density = screen pixels ÷ screen inches. dp (density-independent pixels): 1dp = 1px at 160 dpi; dp = px × 160 ÷ density. Example: a 1.5-inch-wide screen is 240dp wide at 120, 160 or 240 dpi (180, 240 or 360 px).

## Breakpoints: overview
- Five breakpoints (Android and web); layouts move from one pane to two or three as width grows; at each step decide what to reveal, divide, resize, reposition or swap. Design for breakpoints, not devices — space is dynamic (multi-window, unfolding) and orientation changes the class.
- Widths: compact < 600dp (phone portrait); medium 600–839dp (tablet portrait, unfolded foldable portrait); expanded 840–1199dp (phone landscape, tablet landscape, unfolded foldable landscape, desktop); large 1200–1599dp (desktop); extra-large ≥ 1600dp (desktop, ultra-wide).
- Android also offers compact/medium/expanded height classes — rarely needed since content scrolls vertically.
- Recommended per breakpoint:
  - Compact: 1 pane; navigation bar or modal expanded rail; simple or full-screen dialog; bottom sheet for actions.
  - Medium: 1 (or 2) panes; navigation bar or modal expanded rail; simple dialog; menu.
  - Expanded and large: 2 recommended (1 possible); modal or standard expanded rail; simple dialog; menu.
  - Extra-large: 1–3 (3 recommended); same navigation; simple dialog; menu.
- Five questions when moving up:
  1. Reveal: show hidden UI (expanded rail by default; list + detail panes) — more space isn't just bigger.
  2. Divide: 1 pane for compact/medium, 2 for expanded/large, consider 3 for extra-large; 2 panes at medium only for low-density content with clear actions (e.g., settings); rotation may change pane count; single immersive pane suits games, movies, video calls, creative tools.
  3. Resize: cards, feeds, lists, panes; keep text lines 40–60 characters at every breakpoint via margins and type styles.
  4. Reposition: reflow cards, add columns, richer photo layouts, more negative space, maintain reachability (move actions from bottom on compact to leading edge on medium/expanded); anchor inner elements left/right/center or fixed (e.g., FAB in rail; button icon and label stay together and centered).
  5. Swap functionally equivalent components for ergonomic reasons: navigation bar (compact) → collapsed rail (medium/expanded); modal expanded rail → standard expanded rail (expanded+); collapsed rail → expanded rail at large/extra-large; basic or full-screen dialog (compact) → basic dialog; bottom sheet (compact) → menu (medium/expanded) for supplemental selection. Don't swap non-equivalents (button ↔ chip or menu); be careful with list ↔ cards.

## Breakpoints: compact (< 600dp)
- Single view, single pane; navigation bar or modal expanded rail near the reachable edge (bottom); 16dp side margins.
- Must transition dynamically when unfolding, rotating to landscape, leaving split-screen, enlarging in multi-window, or resizing free-form windows.

## Breakpoints: medium (600–839dp)
- Single pane recommended (e.g., focused video call); navigation rail with one pane, navigation bar with two panes (to use full width); rail may hide in secondary destinations if back returns to primary.
- Two panes only for low-density content; each 50% width (no custom widths); drag handle can expand a pane to 100%.
- Margins 24dp; spacer between panes 24dp.
- Transitions on fold, rotation, full-screen ↔ split, multi-window, free-form resizing.
- Reachability on landscape tablets/unfolded foldables: top 25% hard to reach — limit interactions there; avoid essentials too close to the bottom edge (hard for larger hands). Ergonomic zones: inconvenient (reach by stretching), comfortable, challenging.

## Breakpoints: expanded (840–1199dp)
- Navigation: a collapsed or expanded navigation rail near the edge. It may hide in secondary destinations if back still reaches the primary one. Use tabs or other in-pane components for sorting, filtering and secondary navigation.
- Two panes are usually best. Use a single pane only for dense or visual content (for example, video).
- Fixed-and-flexible: the fixed pane defaults to 360dp. Split-pane: two flexible panes with a centered spacer (navigation + first pane = 50%).
- Margins 24dp; spacer 24dp. Transitions on folding, rotating to portrait, split-screen, multi-window, resizing.

## Breakpoints: large (1200–1599dp) and extra-large (≥1600dp)
- Mostly for laptop and desktop web; not every product needs them.
- Navigation: a collapsed or expanded rail, chosen by the amount of content. The expanded rail suits extra-large; collapse it when space is needed or deeper in the hierarchy. Tabs or in-pane components handle sorting, filtering and secondary navigation.
- Two panes recommended; single pane only for dense content or media. Fixed panes default to 412dp. Split-pane keeps the spacer centered even with an expanded rail (navigation shrinks the leading pane).
- Extra-large: a standard side sheet can be the third pane (rail visible, collapsed or hidden); no more than three panes; side sheets max out at 400dp versus the 412dp recommendation.
- Margins and spacer 24dp. Watch line length for readability. Transitions on split-screen, multi-window, resizing.

## Bidirectionality and RTL
- RTL languages (Arabic, Hebrew, Farsi, Urdu; more than 2 billion people) need mirroring, plus global writing and culturally appropriate icons. Material components support RTL through leading/trailing naming, but some cases need extra configuration.
- Mirroring: alignment and order flip and reading starts top-right. Not everything mirrors: charts and graphs stay LTR in Persian and Urdu.
- Text rendering has two parts: alignment and directionality. RTL text is right-aligned and flows right to left. Common problems: text entry, caret position, punctuation, phone numbers, URLs. Keep the domain to the right of the username in email addresses. Never render RTL content with LTR directionality (it scrambles word order).
- Icons:
  - Mirror directional icons (back/forward, send; help in some languages such as Urdu and Persian).
  - In Hebrew, timelines and media controls stay LTR.
  - Icon meanings vary by culture.
- Time:
  - Linear time and progress run right to left (except Hebrew, which stays LTR); circular progress stays clockwise.
  - Media player controls are always LTR.
  - Clocks keep LTR time and clockwise motion, with AM/PM placed on the left and surrounding buttons mirrored; 24-hour clocks are common.
  - Never mirror clock icons, circular refresh icons, or clockwise-arrow progress.
- Canonical layouts (list-detail, feed, supporting pane) all mirror.
- Components:
  - Badges move to the top left.
  - Toolbar tool order mirrors (FAB on the left in a floating toolbar).
  - App bars mirror, with arrows flipped.
  - The navigation rail and expanded rail sit on the leading edge (right in RTL), with mirrored icons.
  - Text field leading and trailing icons swap (signifier, valid/error, clear, voice, dropdown).
  - The input chip's trailing icon stays at the end (left in RTL).
  - Swipe actions and predictive back mirror.

## Canonical layout examples: overview
- Examples showing how to apply the scaffold, available in code (Compose, MDC-Android). Three types, each with compact, medium and expanded configurations:
  - Feed: a configurable grid of cards for browsing lots of content.
  - List-detail: two side-by-side panes for a list and the selected item.
  - Supporting pane: a primary area (about two-thirds) plus secondary supporting content.
- Custom layouts build on these, or layer scaffold parts. Layering (the levitate strategy) floats panes for focused tasks such as reviewing a basket, replying to comments, or creating an event.

## List-detail
- Parent-child pairs: messages and conversation, file browser and folder, artist and album, settings and category, inbox and email. Good for reaching details from long lists.
- Panes: compact 1 (list or detail); medium 1 recommended for dense content or deep focus, 2 for browsing collections quickly (use a navigation bar or modal rail to free width); expanded, large and extra-large 2.
- Behavior:
  - Single pane: back button in the detail view only.
  - Two panes: selected state in the list only; guide focus with grouping.
  - Nothing selected: one pane shows the list; two panes show placeholder content in the detail pane (or an empty state when a foldable opens). With multi-select, keep the most recently used pane when collapsing.
  - Item selected, going from one pane to two: show both with the item's details.
  - Going from two panes to one: usually the detail view with an app bar; the list with the item selected if selection doesn't navigate deeper (multi-select). Return to whichever view was shown before.
  - Folding with an item selected shows the detail.
- Keep state across detail views (read/unread, scroll position).

## Supporting pane
- Primary (focus) content plus secondary content that only makes sense alongside the primary. Uses: productivity, document editing and commenting, media browsing. For parent-child content use list-detail instead.
- Placement: compact and medium put the supporting pane below the focus pane at flexible width (a bottom sheet on compact keeps focus on the primary). Expanded puts it beside the focus pane (leading or trailing) at a fixed 360dp.

## Feed
- A grid for browsing and discovery (news, photos, social), using cards and lists. Grids go from one column to many. Mixed sizes and positions show relationships; order follows position; items reflow on rotation, unfolding and multi-window.
- Compact: a vertical stack of full-width items. Medium: multiple columns with varied widths. Expanded and up: more columns, and column width can grow.
