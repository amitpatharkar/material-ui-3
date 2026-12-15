# Carousel

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Carousel: overview
- Shows visual items (images, video) with optional labels. Six layouts: multi-browse, uncontained, uncontained multi-aspect ratio (new Nov 2025), hero, center-aligned hero, full-screen. Start- or center-aligned. Item visuals parallax while scrolling, and items resize as they move.
- New in M3 (no M2 equivalent). Items change shape when scrolled and snap into place. Hero layouts move one item at a time; multi-browse scrolls several.
- Research (two studies, 200+ participants): carousels felt good for exploring varied content; a peeking or squished item strongly signaled more to swipe; people expected about 10 items in a multi-item carousel; all designs tested as similarly usable.

## Carousel: specs
- Parts: container plus large, medium and small items. Colors: surface container. States: enabled, hovered, focused, pressed, disabled.
- Items adapt to container width. Large items have a customizable maximum width; small items are 40–56dp.
- All layouts are vertically centered with 8dp top/bottom padding and 8dp between items; item corner radius 28dp unless noted:
  - Multi-browse (at least one large, medium and small item): 16dp padding on both sides; large width dynamic or user-set; medium dynamic; small 40–56dp.
  - Uncontained (items scroll to the container edge): 16dp leading padding; items bleed over the padding while scrolling.
  - Uncontained multi-aspect ratio (16:9, 9:16, 1:1, 3:4 items): 16dp leading padding only.
  - Hero (one large and one small item at least): 16dp padding on both sides; small 40–56dp.
  - Center-aligned hero (one large and two small at least): 16dp padding on both sides.
  - Full-screen (one edge-to-edge item): no padding; 16dp between items.

## Carousel: guidelines
- A scrollable set of mostly visual items with brief adaptive text. Any layout can be centered (center-aligned hero is the most common).
- Scrolling: default (free) scrolling suits uncontained; snap-scrolling suits multi-browse, hero and full-screen.
- Choosing a layout:
  - Multi-browse: many visuals at once (photos, event feeds), dynamic feel. On compact, at most three items when they carry text; avoid it for text-heavy or complex images.
  - Uncontained: a traditional carousel with one item size flowing past the edge; good for custom or text-heavy items (text above or below isn't masked); free or snap scrolling.
  - Uncontained multi-aspect ratio: like uncontained, but item widths range from 9:16 to 16:9; only when items genuinely vary in width.
  - Hero: spotlight one large item (movies, featured apps) with a peek at the next; snap scrolling; on compact, one large plus one small.
  - Center-aligned hero: an extra preview on the leading side, so the large item sits centered.
  - Full-screen: immersive, vertically scrolling feeds (video articles, headlines) with overlaid text and UI; portrait only on compact and medium (never landscape); snap scrolling only, with items snapping to the container edges.
- Items stay fully visible (except uncontained), resize and snap as they move. Keep large items big enough to recognize.
- Accessibility requirement on vertically scrolling pages (not full-screen): provide a way to see every item without horizontal scrolling. Recommended: a "Show all" button below that opens a vertical page of all items, or an arrow icon button in the carousel header.
- Anatomy: a rectangular container of any size (the number of visible items depends on layout and breakpoint); items with no fixed width that become large, medium or small. Adjusting the large maximum width changes how many fit (narrow only with simple images on compact).
- Text is optional and brief: at most two lines on compact unless the background is simple; adapt per size (full title on large, hide the title on medium, abbreviate on small). Text-heavy content → uncontained layout or cards.
- Adaptive: about three items on compact; more, and larger, on bigger screens; full-screen always shows one.
- Behavior: parallax on scroll. Free scrolling stops anywhere (uncontained only); snap scrolling realigns items to the layout when released.

## Carousel: accessibility
- People must be able to reach the carousel, move between and activate items, and skip past it.
- Vertical pages (not full-screen) need a non-horizontal way to see everything:
  - No header: a "Show all" button below with 4dp padding, opening a vertical page of all items.
  - With a header: a 48dp arrow icon button beside the leading-aligned header; repeat the header on the "show all" page.
  - Prefer these patterns. If an alternative is needed, put "show all" in nearby navigation or controls above or below the carousel, never inside it, beside it, or covering it.
- Feedback: a slight shape change plus ripple on tap; hover state and click ripple with a cursor.
- Focus: Tab lands on the first item (not the container); Tab or arrows move between items; up/down arrows leave to the next element (for example, "show all"); Space or Enter activates.
- The container has the container role and a label. Each item announces its position and the total ("item 2 of 8").
- Reduced motion: no parallax and no growing items (all the same size), reaching the window edges to avoid clipping; hero layouts show the small item only partially.
