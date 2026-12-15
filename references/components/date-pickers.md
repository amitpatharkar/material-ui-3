# Date Pickers

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Date pickers: overview
- Show past, present or future dates. Variants: docked, modal, modal input. Make today and the selected date obvious; use familiar calendar patterns.
- From M2: bigger titles and labels with more spacing for 48dp targets; new colors; no shadow. Renamed so names don't depend on device: desktop → docked; mobile picker → modal date picker; date input → modal date input ("modal" signals that an action is required).

## Date pickers: specs
- Docked:
  - Parts: outlined text field, month and year menu buttons, navigation icon buttons, weekday labels, dates (unselected, today, outside the month, selected), text buttons, container.
  - Month and year selection opens a menu (header, list with selected and unselected items).
  - Colors: container surface container high; selected date primary with on primary; today outlined or text in primary; other text on surface or on surface variant. The menu uses outline variant dividers and surface variant highlights.
  - Configurations: day, month and year selection.
- Modal:
  - Parts: headline, supporting text, header, icon buttons, weekday labels, today, unselected and selected dates, text buttons, menu button, divider.
  - Range mode adds month subheads, an in-range active indicator and in-range dates.
  - Colors: container surface container high; selected primary; range fill secondary container with on secondary container; divider outline variant.
  - Configurations: single date, date range, year selection.
- Modal date input:
  - Parts: headline, supporting text, header, icon button (switch to calendar), outlined text field(s), text buttons, divider.
  - Colors: surface container high container, primary accents.
  - Configurations: single date, date range.
- Date and year element states: enabled, disabled, hovered, focused, pressed (ripple). (Dimensions are in token modules.)

## Date pickers: guidelines
- Pick a date or range, suited to context: in dialogs on compact screens, as text-field dropdowns on medium and expanded.
- Docked: an input field by default, with a dropdown calendar on tap; both can be used. Good for both near and far dates. Month and year are changed with arrows or dropdown menus; the year menu replaces the calendar view; the picker resizes dynamically and appears just below its field.
- Modal: swipe horizontally for months; tap the year and scroll vertically for years. Not for distant dates such as birthdays (use modal input or docked). Range mode (flights, hotels): tap start and end; months scroll vertically.
- Modal input: typed numeric entry for a date or range in a dialog. It can be the default when no calendar is needed; a plain text field with a format hint also works in forms. Switch between picker and input with the edit/calendar icon.
- Compact: a full-screen modal picker for readability and bigger targets (adds a close X and Save). Medium and expanded: the docked picker.
- Selection is shown by color. Ranges mark the start and end with a subtle connecting highlight between them; today is distinguished from the selection by color and fill.
- Modal pickers enter and exit like dialogs and are closed by OK, Cancel, or tapping outside (otherwise they keep focus).
- Pickers don't scale up responsively at larger breakpoints.

## Date pickers: accessibility
- Manual text entry must always be possible: the docked text field, or the edit icon in modal pickers. All targets are 48×48dp; don't increase density.
- The calendar icon is the only way into the picker, keeping it optional and reducing keystrokes; the field and the icon are separate tab stops.
- Format the date after Enter or blur, never with input masks while typing (they change what screen reader users typed). Accept dashes, spaces, slashes, dots and leading zeros.
- Remove the Clear button if it isn't needed (fewer tab stops).
- Show keyboard shortcuts in tooltips (also read in the hint), for example on the previous-year button. Weekday abbreviations aren't focusable; their tooltip appears on hover.
- Dates need ≥ 4.5:1 contrast.
- Keys: Enter selects, then closes and saves; Page Up/Down = same date next or previous month; Home/End = start/end of month; Shift+Page Up/Down = same date next or previous year; Shift+M = month dropdown; Shift+Y = year dropdown.
- Labels: the field label states the purpose (for example, event date) and matches the placeholder when empty; helper text gives the format (default MM/DD/YYYY, customizable). Previous/next and dropdown controls are buttons; weekday labels are column headers; the month grid is a grid. Dates are announced in full ("Monday, August 17…" with year), not just the number.
