# Time Pickers

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Time pickers: overview and specs
- Place on a page, inside lists and sheets, or as modals. Scroll pickers inline, dial pickers modal; both can switch to an input picker for typing. Support 12- and 24-hour time and horizontal or vertical layouts. Hours and minutes only; easy to use on mobile. Can pair with a weekday choice.
- Oct 2026 (Expressive; called "vibrant" in Compose): added the scroll time picker; restyled input and dial pickers with higher-contrast fields and dial selector and expressive AM/PM buttons; removed the "select time" label. Baseline input and dial pickers are no longer recommended.
- Configurations:
  - Inline: scroll and input (baseline input was modal only). Modal: all three.
  - Dial layout: vertical (mobile default) or horizontal.
  - 24-hour mode drops AM/PM (narrower modal); the dial gets an outer ring 0–11 and an inner ring 12–23.
- Parts:
  - Scroll picker: scroll fields, separator, period selector, input-mode toggle.
  - Input/dial picker: hour and minute fields, separator, container, period selector, dial container with labels, selector track, center and handle, text buttons, toggle icon button.
- Colors:
  - Expressive: surface container lowest fields and container; primary container with on primary container for the active value; on surface and on surface variant text; outline; primary accents.
  - Baseline: surface container high or highest; tertiary container for the selected AM/PM; primary for the dial handle.
- States: enabled, hovered, focused, pressed, disabled, error for fields and AM/PM; enabled, hovered, focused for dials.
- Baseline measurements:
  - Container: 24dp padding all round; dynamic size; headline left-aligned.
  - Input fields: 96×72dp; period selector 52×72dp.
  - Dial picker: time selector 96×80dp (114dp wide for 24-hour vertical); period selector 52×80dp vertical or 216×38dp horizontal.
  - Dial: 256dp; handle 48dp; center dot 8dp; track 2dp.

## Time pickers: guidelines
- For entering a specific time (alarms, meetings, ranges). Prefer inline placement so context stays visible; otherwise put them on sheets, menus or modal dialogs.
- Scroll picker: compact, best inline (also in sheets, menus, modals); preferred over the dial when people need to see surrounding content.
- Input picker: keyboard entry, inline or modal. Dial and scroll pickers can always switch to it (keyboard icon); switch back with the clock or swipe icon.
- Dial picker: the most engaging but the largest; modal only; not for very fine precision (for example, stopwatch milliseconds).
- 24-hour: adapts automatically (no AM/PM; inner dial for 12–23, and 00 on the outer ring).
- Use a time picker only when any minute can be chosen. For preset times use button groups (when some options are unavailable) or menus or combo boxes (for limited ranges).
- Customization: expressive typography (stretched, narrowed, rounded) needs taller scroll fields so neighboring values stay at least half visible; keep contrast for active and inactive numerals.
- A modal shows the container above a scrim; inline usually doesn't need one. Never remove the input toggle without providing one nearby.
- Placement: inline first (can show and hide); on touch devices a scroll picker in a menu if inline isn't possible; modals rarely, when the UI is too busy (dial is modal only).
- Adaptive:
  - Scroll and input fields resize evenly to fill their container (bigger targets in large panes).
  - Dials switch orientation or variant instead of scrolling or being cut off: vertical → horizontal on larger screens or in landscape; switch to scroll or input when height is very limited or zoomed.
- Behavior:
  - Scroll: swipe and snap, or tap a neighboring value.
  - Dial: opens with hours active, then minutes after choosing; tap a field to reopen its dial.
  - Input: tap a field to type; errors appear below with the field shown in error colors.
  - Modals behave like dialogs: OK confirms; Cancel or tapping the scrim discards.

## Time pickers: accessibility
- Must support entering hours, minutes (and seconds or milliseconds where relevant) by assistive tech, choosing 12/24-hour, and typing directly (the input toggle is built in).
- Targets: scroll field values (active or inactive) at least 48dp tall; AM/PM and the toggle at least 48×48; each dial item at least 48×48.
- Keys: Tab and Shift+Tab move between elements; arrows move between hour and minute, switch AM/PM within its radio group, and step scroll values; Space or Enter activates, enables typing, and confirms.
- Focus starts on the hour field. On the dial, Enter on a field moves focus into the dial, starting at hour 12 or minute 0; Right/Down go clockwise, Left/Up counterclockwise; Enter confirms.
- Roles: dial fields are toggles; input fields are text inputs; scroll fields are rotors; AM/PM is a radio group; picker toggles, OK and Cancel are buttons. Dial values are announced with context, for example "hour 7 of 12", "hour 23", "minute 24 of 60".
