# Split Button

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Split button (new May 2025; Compose and MDC-Android Expressive)
- Overview: a main action plus a menu of related actions, made of a leading button and a trailing menu icon button. Sizes XS–XL (same as buttons); colors elevated, filled, tonal, outlined.
- Specs:
  - The leading button can show label, icon, or both; the trailing button always shows the menu (expand/collapse) icon.
  - Colors and state layers are the same as buttons, but the color doesn't change when selected (only a state layer applies).
  - Inner corners change shape on hover, focus and press. When selected, the trailing icon becomes centered.
  - Text and icons are optically centered when the halves are asymmetric. The unselected menu icon is shifted from center by XS −1, S −1, M −2, L −3, XL −6dp.
  - The gap between halves is always 2dp; inner corner radius XS 4, S 4, M 4, L 8, XL 12dp.
- Guidelines:
  - Hides extra options to reduce complexity; works alone or with other buttons and groups. Default size S; scale up on large screens or for hero emphasis; it may differ in size from nearby buttons.
  - Normally opens a menu (can be customized to open, for example, a card); don't alter menus in unusual ways.
  - Leading label 1–2 words with a matching icon; never change the trailing icon (it rotates). Mirror for RTL.
  - Behavior: the trailing icon rotates 180° inward on open and close, with shape morph, using the standard (not expressive) motion scheme.
  - Menu placement: aligned to the trailing button when possible, otherwise to an edge of the button (top or bottom, left or right aligned), 4dp away.
- Accessibility:
  - Each half needs a 48×48dp target (XS and S are shorter, so targets must extend to 48dp).
  - Focus goes leading then trailing (order may depend on OS and direction). Tab moves; Space or Enter activates.
  - The leading button is labeled like any button. The trailing button announces expanded or collapsed state and that more related options exist (for example, "more watch options" beside "watch later"). Label the opened menu per menu guidance.
