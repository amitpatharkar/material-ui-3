# Designing for desktop

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Desktop: overview
- Android apps run on desktop via Chromebooks/Googlebooks, tablets docked to folios, phones on external monitors — design so it isn't a stretched phone app.
- Principles: adaptive from the start (flexible, modular hierarchy); more screen, more done (denser layouts showing more, not scaled-up elements); refine motion (small/short moves faster; large/long moves slower or simpler — duration tied to distance and size); multitasking in-app (panels, multi-window views); balance efficiency with simplicity (fewer steps, still clear); all inputs equal (touch, pointer, keyboard).

## Desktop: layout
- Desktop apps open at medium or large windows and can expand to extra-large; higher expectations for density.
- Use multi-column / multi-pane layouts at medium and larger; a single pane should be width-capped and centered.
- Start from canonical layouts: feed (long scrolling content), list-detail (select and open, e.g., chat, email), supporting pane (extra tools/info).
- Adapt components across breakpoints (navigation bar → navigation rail at medium+ to free vertical space).

## Desktop: interaction
- Provide single-click controls, keyboard shortcuts, clear hover and focus states.
- Drag and drop (files, text, cards, list items, input chips): dragged state + elevation on pickup; dragged item translucent so targets show beneath; highlight valid targets (border or insertion point); always a single-click alternative (e.g., + button opening a menu). Invalid target: prohibitive cursor; failed drop returns to origin or dissolves. Pointer drags start instantly (unlike touch long-press).
- Zoom: zoom-first content (maps) — scroll zooms; pan-first content (canvas) — Ctrl/Cmd + scroll zooms; dedicated +/− buttons for single-pointer access; two-finger pinch on touchpads. Panning: zoom-first — click-drag once zoomed; pan-first — vertical scroll, Shift+scroll horizontal, two-finger swipe.
- Secondary actions: hide until needed; context menus via secondary click, long press or overflow button; hover reveal allowed but never the only path.
- Multi-select: Ctrl/Cmd+click individual, Shift+click range, click-drag group, Ctrl/Cmd+A all.
- Refresh: Ctrl/Cmd+R plus a dedicated refresh button (for non-touch pointers and assistive tech).

## Desktop: components
- Navigation rails, menus, side sheets, dialogs, carousels are optimized for large screens.
- Don't stretch buttons/text fields full-width on desktop — keep default widths and padding.
- Navigation bar → navigation rail at medium+; at extra-large consider expanded rail by default for readable labels.
- Replace bottom sheets on desktop (cursor travel, obstruct content): press-and-hold/overflow sheets → right-click context menus; complex tools/config → side sheet without scrim; decision-requiring modal sheets → dialogs (attention is higher on screen). If a bottom sheet is kept, detach it from the window's bottom edge.
- Carousels: show direct navigation targets on hover; only hero carousels have built-in next/previous; others can add them on hover/focus; add a persistent "Show all" button; hero and full-screen carousels can use pagination dots. Scroll: wheel for vertical hero, Shift+wheel horizontal, two-finger swipe; single-pointer alternative required.
