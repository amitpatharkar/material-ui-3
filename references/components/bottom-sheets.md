# Bottom Sheets

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Bottom sheets: overview
- For compact and medium breakpoints. Two variants: standard and modal. Content is secondary to the main content; the sheet can be dismissed to get back to it.
- Changes from M2: new color mappings with dynamic color; 28dp top corner radius; maximum width 640dp; optional drag handle with an accessible 48dp touch target.

## Bottom sheets: specs
- Parts: container, optional drag handle, scrim (modal only). Both variants otherwise share specs.
- Colors: container surface container low; drag handle on surface variant; scrim (on Android the system handles scrim color and opacity).
- Measurements:
  - Full width up to a 640dp maximum. Above 640dp windows, 56dp top and side margins; otherwise a 72dp top margin.
  - Drag handle centered with 16dp padding above and below. Height is variable.

## Bottom sheets: guidelines
- Supplementary content and actions on mobile: menus (list or grid), actions, extra content. Only the container is required; optional list items, dividers and media (thumbnails, images, video).
- Standard sheets coexist with the main UI so both can be used at once, especially when the main area scrolls or pans (for example, a music player, or location details over a map). They can have preset heights from preview to full screen; at full height, an app bar with a collapse control returns the sheet to its start position.
- Modal sheets sit in front of content like a dialog, blocking the app until confirmed or dismissed. They suit menus and long action lists with descriptions and icons, as a mobile alternative to inline menus or simple dialogs, and are used in mobile apps only.
  - The initial height is capped at 50% of the screen; taller content can be dragged to full screen and scrolled.
  - Dismiss by choosing an item, tapping the scrim, swiping down, or a close control in the sheet's app bar (required when full-screen).
- Adaptive:
  - Compact: full width, elevated above content.
  - Medium and expanded: default maximum width (overridable); use non-transient surfaces such as floating sheets for complex flows.
  - Expanded and up: can swap to a side sheet with similar content.
- Behavior:
  - Optional expand/collapse toggle between fully raised and collapsed (set by the system or the person).
  - The drag handle can be dragged or selected to cycle preset heights or close; tapping the scrim always closes. If there are multiple heights but no drag handle, provide a single-pointer way to change height.
  - Content scrolls when it overflows, including horizontally, independent of the page.
  - Supports predictive back: the sheet detaches from the side edges and the previous screen previews; release or fling commits, or the person cancels.

## Bottom sheets: accessibility
- Resizing must not depend on touch gestures. When resizing is enabled with a drag handle, the top 48dp of the sheet is the interactive area.
- The drag handle is focusable (keyboard, switch) and has a visible focus state. Selecting it cycles through heights; if there's no handle, provide a button that does this.
- Tab lands on the handle; Space or Enter toggles heights. Label only the handle, with the role of button.
