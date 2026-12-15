# App Bars

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## App bars: overview
- Describe the current page and offer 1–2 essential actions; holds labels and page navigation (use a toolbar for page actions). Variants: search app bar, small, medium flexible, large flexible. On scroll it gets a fill color to separate from content. Can animate on and off screen together with another control bar (for example, a chip row).
- May 2025 (Expressive):
  - Renamed "top app bar" to "app bar".
  - Added the search app bar: icons inside or outside the field, centered text, opens search view.
  - Medium and large flexible versions replace the old medium/large (no longer recommended): shorter overall height, larger titles, subtitles, left or center alignment, title wrapping, more room for images and filled buttons.
  - Small gains subtitle, center alignment and flexible elements.
- From M2: new color mappings with dynamic color; no shadow on scroll (color fill instead); larger text; shorter default height.

## Specs
- Variant status in Expressive:
  - Search app bar: new.
  - Small: kept; it absorbs the old center-aligned bar as a centered-text configuration.
  - Medium and large (baseline): not recommended; replace with medium flexible and large flexible.
- Text (including subtitle) can be leading-aligned (default) or centered (Expressive). (Exact dimensions are in token modules and weren't captured.)
- Parts: container, leading button, headline, subtitle, trailing elements.
  - Optional additions: an image or logo, a subtitle, or one filled (primary or tonal) icon button in default or wide size in place of the trailing icons.
  - Don't customize heading or subtitle sizes, and don't overload with actions.
  - On small bars an image can replace the text. Medium and large flexible bars hug their content, so they grow taller with a subtitle.
- Search app bar parts: container, leading icon button, search container with hint text, trailing icon or avatar. Trailing actions can sit inside and/or outside the field; tapping opens search view.
- Color: all app bars use surface, on surface, on surface variant, and switch to surface container on scroll. The search app bar uses surface; on surface variant for icons and hint; surface container for the search field (which can change on scroll); surface container highest.
- Baseline medium/large (deprecated): container, leading button, trailing icons, headline; surface and on surface colors.

## Guidelines
- Usage: page-related content and actions (navigation, headline, images) plus 1–2 essential actions, which can include global controls such as search or notifications.
  - Ideally one action, two at most. The primary action should change or exit the whole page (send, save, edit). Put many actions in a toolbar; avoid overflow menus in the app bar.
  - Boost one key action with a filled or tonal (optionally wide) icon button, but never several filled or tonal buttons.
- Variant choice: search app bar for home pages where search is central; small for dense layouts or after scrolling; medium flexible for a bigger headline (collapses to small); large flexible to emphasize the headline.
- Search app bar:
  - The field always includes the word "Search" (alone, scoped to an area, or with the product name), capitalized appropriately.
  - Up to two trailing icons plus an avatar on mobile, inside or outside the field, most-used first; more actions go in a toolbar.
  - The leading slot can hold the product logo (decorative, or go home/refresh), never a way to open the navigation rail.
  - Up to four trailing icons on large screens.
  - The search field defaults to surface container; on darker backgrounds use a lighter color such as surface bright, keeping at least 3:1 between text and field.
- Container: straight corners only (curves imply it expands); default height; full window width.
- Logos: high quality and relevant; replace text on small bars, sit above text on others.
- Leading button is for navigation: a menu icon opening a modal expanded rail, or back.
- Headline: names the page, section or product; keep it short. Never truncate: use medium or large flexible and wrap to at most two lines; never wrap in the small bar. Leading or centered.
  - Headline type: search = body large; small = title large; medium flexible = headline medium; large flexible = display small.
  - Subtitle type: small = label medium; medium flexible = label large; large flexible = title medium.
- Trailing icon buttons: up to two, most-used nearest the headline; not for opening "more" menus (use a toolbar); only one if styled filled or tonal. Prefer filled icons; outlined is acceptable, for example for unselected toggles.
- Adaptive:
  - Always 100% window width; trailing actions collapse into overflow on small widths and return when wider.
  - The search field fills all space between leading and trailing elements up to 312dp, then grows to fill only 50% of it.
  - Mirrors for RTL.
- Behavior:
  - Starts the same color as the background and fills with contrast on scroll; can stay fixed or hide on scroll up and reappear on scroll down.
  - Optionally stays transparent on scroll with filled icon buttons floating over content (narrow back button to save space).
  - Medium and large flexible bars can compress to small on scroll and stay small until back at the top; never transform into a search app bar.

## Accessibility
- People must be able to tell which page they're on, act or navigate, and keep access to app bar actions while scrolling.
- Interaction feedback: ripple on tap; hover state and click ripple with a cursor; focus ring with keyboard or switch.
- Initial focus goes to the leading button. Tab moves between items; Space or Enter activates.
- Search bar colors: default surface container field with on-surface-variant label; surface bright on dark backgrounds; any custom mapping must keep ≥ 3:1 between text and field.
- The title's accessibility label matches its visible text, with extra context if needed (screen readers append the role). Label icon buttons by the action they perform (for example, view on map).
