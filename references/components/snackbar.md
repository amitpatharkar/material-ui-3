# Snackbar

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Snackbar: overview and specs
- Brief, non-interrupting messages, usually at the bottom. They either disappear on their own or persist until acted on (M3 makes both dismissive and non-dismissive behavior explicit; new colors).
- Parts: container, supporting text, optional action, optional close icon.
- Colors: inverse surface container, inverse on surface text and close icon, inverse primary action.
- Configurations: one line; one line with action; two lines; two lines with action; two lines with a longer action (stacked). (Dimensions are in the token module.)

## Snackbar: guidelines
- Tells people about a process the app has done or will do; shown briefly near the bottom without blocking browsing. One at a time. At most one action; dismiss or cancel actions are optional.
- Snackbars are low priority with an optional action and auto-dismiss. Dialogs are high priority and block until acted on.
- Web requirement (auto-dismiss is inaccessible for low vision and people who need more time): either repeat the information inline near the trigger (for example, the save button changes to "saved"), or make the snackbar actionable so it stays until acted on.
- Text: directly about the process; one line ideally, up to two on mobile. No icons (use another component if one is needed). No stylized text or inline links (use a button or another component).
- Container: an opaque solid background with a shadow (slight transparency is OK if legible); wider containers in wide layouts for longer text; don't significantly change its shape. The action must differ in color from the label; never use filled or elevated buttons inside.
- Action: a single text button in a distinct color; a long action can drop to a third line; "Undo" is a good use; a dismiss action is usually unnecessary. Never the only route to a core feature.
- Placement:
  - At the bottom, in front of content, nudged up to clear FABs or docked toolbars.
  - Not over navigation or frequently used targets. On web, never fully cover a focused or actionable element (resize instead).
  - Full width only when there's no persistent navigation (app bar, navigation bar); a full-width snackbar can push FABs up.
  - Always above FABs, never in front of or behind them.
- Responsive:
  - Compact: grows vertically from 48 to 64dp for one or two lines, keeping fixed side and bottom margins.
  - Medium and expanded: grows horizontally (aim for one line with an optional button; 40–60 characters ideal), with a flexible trailing distance. Left- or center-aligned, but consistent; never flush against an edge; never side by side.
- Behavior:
  - Appears without warning but doesn't block.
  - Without an action, auto-dismisses after 4–10s depending on platform (on web only with inline feedback too). With an action, stays until acted on or dismissed.
  - Consecutive snackbars show one at a time; an updated message can replace an outdated one immediately. Never stack them, and don't animate other components (such as the FAB) along with them.

## Snackbar: accessibility
- Alert without disrupting; actionable snackbars must be focusable and operable.
- Actionable snackbars never auto-dismiss; others stay long enough to read (commonly 4–10s). Keep the default colors so they stand out.
- (Material Web has no snackbar yet; the guidance applies to custom builds.)
- Focus:
  - Announce the message but don't move or trap focus.
  - On web, offer a documented shortcut (for example, Alt+G) to reach actionable snackbars.
  - On exit, return focus to the triggering element or the next logical one (Compose may go to the nearest visible or first actionable item).
- Keys: Tab moves between interactive elements; Esc dismisses a focused snackbar.
- Announce through a polite live region on Android and web (polite by default on iOS 17+). At app launch, announce after the page title without taking focus.
