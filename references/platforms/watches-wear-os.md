# Watches (Wear OS)

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Watches: overview (M3 Expressive on Wear OS)
- What's new for round screens:
  - A shape system with edge-hugging containers and buttons.
  - Physics-based spring motion.
  - Shape morphing: controls change corner radius when interacted with (for example, when selected).
  - Rich color: dynamic color and deep tonal palettes, with three main colors plus specific roles.
  - New type roles: arc text (curved titles) and numeral text (large stylized digits), on a type scale optimized for round screens.

## Watches: foundations
- Anatomy:
  - Watch face: time, complications (customizable contextual details such as heart rate or progress), and ongoing activities (timers, media, workouts).
  - Physical buttons: rotating side buttons (volume, scrolling), system buttons (OS functions; not customizable), and multifunction buttons (app actions such as start/stop).
- Principles: adapt to screen sizes; keep interactions short to save battery; focus on one or two tasks, not a full app (glanceable agenda, not a calendar grid); test while moving; keep content relevant to time, place and activity; navigation complements the phone.
- Work offline: show network state with an offline icon or a dialog.
- Cross-device: the watch often depends on the phone; split tasks according to each device's strengths.
- Always-on displays show ambient content (timers, workouts); limit illuminated pixels.

## Watches: layout
- Principles: important content at the top; few choices so tasks take seconds; shallow navigation, shown inline.
- Standard layouts: time text on most screens, page title, edge-hugging action button, scroll indicator when more content exists (Figma kits available).
- Non-scrolling layouts suit focused single-screen tasks: media players, pickers and switchers, fitness tracking, confirmations. Scrolling layouts suit lists, message threads, contacts, menus.
- Tiles: glanceable widgets reached by swiping from the watch face; fixed height, no scrolling; for timely updates and frequent quick tasks (goal progress, weather).
- Notifications expand for more interaction (reply, open a map location, play); templates exist for messaging and calendar.
- Adaptive: design for the smallest common size first (192dp); set margins and padding as percentages to avoid clipping; add content on larger screens (above 225dp); test with font scaling and bold text. The M3 Compose (Wear) library adapts automatically.

## Watches: styles
- Type: numeral styles (a few digits, more expressive at large sizes, no localization concerns) and arc text (letter spacing tuned for curved text at the top or bottom edge, such as titles, confirmations, CTAs).
- Color: black backgrounds (unlike tinted phone backgrounds) to save battery. Roles tuned for dark low-light and light daylight use. Keep on-colors on their containers (on-primary on primary, on-primary-container on primary-container) so legibility survives contrast changes; avoid "primary dim" on primary or primary container.
  - Pairing guidance: primary dim highlights important elements and tertiary gives standout feedback; tertiary and primary for main actions with secondary container for complementary ones when the main action is unclear; secondary and primary container for two equally important options.
- Motion: expressive transitions for state and hierarchy changes (for example, selection).
- Haptics: use system patterns and tokens, synchronized with motion and sound; strong for key moments (payment confirmation), subtle for precision tasks (list scrolling).
