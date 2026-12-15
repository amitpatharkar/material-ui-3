# Side Sheets

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Side sheets: overview
- Optional content and actions beside the main content without interrupting it. Variants: standard and modal. Can navigate to other regions within the sheet and include a back icon.
- Availability: MDC-Android only (not Flutter, Compose or web).
- From M2: RTL support (sheet on the left), new color mappings, 16dp corner radius on modal side sheets.

## Side sheets: specs
- Standard: headline, close icon button, container, optional divider. Colors: surface container, on surface variant (text and icons), outline variant (divider).
- Modal: optional back icon button, headline, close icon button, optional divider, optional action buttons, scrim. Colors: surface container low, on surface variant.
- Measurements (both):
  - 24dp start/end padding (16dp start padding when there's a back icon in modal); 12dp between top elements.
  - Bottom action area 72dp tall with 16dp top and 24dp bottom padding, left-aligned.
  - Maximum width 400dp; 16dp margins when detached.

## Side sheets: guidelines
- Standard side sheets are mostly for medium to expanded windows (tablet, desktop). They're a predictable surface for contextual actions and information that complement the main content and stay visible while people use it (filters, supplemental features, photo details).
- Modal side sheets are preferred on compact (mobile). Same content, but they must be dismissed before using the content beneath.
- Fixed width, usually full height. Place along the screen edge, usually the right (away from left navigation); a 16dp inset is fine, but don't inset further (unclear position and scrolling, hides content).
- Only the container is required. Optional parts:
  - Back icon button (exit or move to another experience).
  - Close icon button (highly recommended; consistent dismissal and better accessibility).
  - Action buttons (save, edit, download; emphasize with elevation, fill or tone).
  - Dividers (separate actions from content, or user content from system content).
  - Content of many kinds (action lists, tables, form controls for settings).
- Adaptive: modal on small screens can become standard on larger ones. Width can be resized to fit the layout. Opening a standard sheet shrinks the body while keeping its trailing margin. In RTL the sheet sits on the left with elements reversed.
- Behavior: scrolls vertically on its own, independent of the page (each keeps its position); never scrolls horizontally or looks like it does. Predictive back on Android: the sheet detaches from the top and bottom edges, the previous screen previews, and content scales in the gesture direction; release or fling commits, or the person cancels.

## Side sheets: accessibility
- A close affordance (close icon button) is always required; without it people can't tell if the sheet is temporary or permanent, or how to close it.
- Actions are reachable in tab order (keyboard or switch) with visible focus. Tab moves to enabled icon buttons; Space or Enter activates them.
- The side sheet's accessibility role is dialog.
