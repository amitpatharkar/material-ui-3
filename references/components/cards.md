# Cards

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Cards: overview and specs
- Hold related elements (images, headline, supporting text, buttons, lists, other components), with flexible layout and size. Variants: elevated, filled, outlined. From M2: new colors, lower elevation with no shadow by default, three official variants.
- Colors: elevated = surface container low; filled = surface container highest; outlined = surface with an outline variant border.
- States: hovered, focused, pressed, dragged, disabled.
- Measurements: 12dp corner radius; 16dp side padding; at most 8dp between cards; start-aligned labels.

## Cards: guidelines
- One topic's content and actions; easy to scan with clear hierarchy; can be the entry to deeper detail (album, trip). Show them in grids, lists or carousels. Don't force content into cards when spacing, headlines or dividers would be simpler.
- Variants are equally functional (pure style choice):
  - Elevated: a shadow, more separation than filled but less than outlined.
  - Filled: subtle separation, least emphasis.
  - Outlined: a visible boundary, the most emphasis.
- Only the container is required; it sizes to content and carries elevation. Content is grouped into blocks by importance.
- Dividers: full-width for expandable regions; inset to separate related content.
- Media: thumbnails (avatar or logo), images, video.
- Text: headline (subject), subhead (byline, location), supporting text (summary, description).
- Avoid text or icons over images; if needed, ensure contrast with a translucent scrim or bounding shape.
- Actions:
  - The whole card can be one target that opens detail.
  - Inside: buttons (learn more, add to cart), icon buttons (save, rate), selection controls (chips, sliders, checkboxes), links in text.
  - Overflow menu in the top-right or bottom-right corner.
- Collections: cards share resting elevation (coplanar) unless picked up. Filter and sort controls sit outside the collection and apply to every card. Layouts: grid (customizable to staggered or mosaic in code), vertical list, horizontal row or carousel.
- Adaptive:
  - Alignment can change as the layout scales. A horizontal card on compact can become a larger vertical card on expanded; start adapting with spacing.
  - Full-width on mobile, multiple columns on large screens (avoid stretching; regroup into rows or carousels).
  - On compact, consider swapping cards for lists while keeping their controls.
- Behavior:
  - Expanding via container transform, for expressive hero moments only. Reveal more by expanding, never by scrolling inside the card (on mobile). Forward/backward transitions for ordinary navigation.
  - Swipe anywhere on one card to dismiss or change state (flag, archive); one swipe action per card; no swipeable content inside (carousels, pagination), and nothing detaches.
  - Pick up and move to reorder: raise elevation; the card floats above everything except app bars and navigation, without pushing other elements.
  - Content taller than the maximum card height is truncated and revealed by expanding; on mobile the expanded card scrolls with the screen (no internal scrolling, avoiding two scrollbars); on desktop, content can scroll inside the card.

## Cards: accessibility
- A card is either a non-actionable container holding buttons and links, or directly actionable itself with no inner buttons. Never nest actions on an actionable surface.
- Feedback: actionable cards ripple on tap and click and show hover; non-actionable cards show neither.
- Every drag or swipe needs a single-pointer alternative (for example, tap or long-press opens a menu or bottom sheet with move and delete). Avoid menus covering the card while it's draggable.
- Focus: actionable cards are tab stops. Non-actionable cards aren't, but every action inside is, all visited before the next card. Space or Enter acts or opens a secondary menu (arrows move through items, Space or Enter selects, Tab exits).
- Screen readers read the card's informative content; hide decorative images. Actionable cards take the button or link role; container cards need no role. Reading order example: heading, image, body, primary button, secondary button.
