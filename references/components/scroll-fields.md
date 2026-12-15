# Scroll Fields

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Scroll fields: overview
- Two input modes: scroll and typed input.
- Three sizes: small (1–2 digits), medium (3), large (4).
- The list can be finite or loop infinitely. Several fields can combine for multi-value or unit selection.
- Availability: Jetpack Compose (Expressive) only; Views and web are unavailable.

## Scroll fields: specs
- Parts: container, inactive numbers, active number, selected container, selected active number, cursor.
- Colors: surface container lowest container; outline stroke; on surface numbers; primary for the selected container outline, the selected active number and the cursor.
- States: enabled, hovered, focused, disabled, for both inactive and active.
- Size: hugs content down to a minimum per size (exact values are in the token module). On larger windows it can fill its container or use a custom fixed size.
- Has a high-contrast mode (limited palette such as black and white).

## Scroll fields: guidelines
- An expressive way to choose from a list, best for numbers but customizable: distance, weight, temperature (paired fields), and similar. Combine them with other controls such as button groups for more precision. For time, use the time picker instead.
- Several fields can sit side by side; label each one when they track different values.
- Always offer keyboard text input through a toggle button near the field (built into the scroll time picker).
- Behavior:
  - Swipe, or tap an inactive value above or below, to move.
  - Values snap to the vertical center; the active value is darker and larger.
  - In text-input mode the focused field becomes a text field (numeric or standard keyboard; strings autocomplete from the first character).
  - Errors appear below the fields and highlight the wrong value.
- Sizes (minimum widths): small, 1–2 digits, 100dp; medium, 3 digits, 144dp; large, 4 digits, 186dp. More digits are possible, but avoid long consecutive lists of 5+ digits: use intervals, or a text field.
- Placement: inline is preferred (for example, ISO, shutter and aperture set together). Otherwise use a non-modal dialog; a modal dialog only when the UI is too cluttered.
- Adaptive: taller and wider on large screens to fill the container.
- Customization: fixed or adaptive size. Crop inactive values to hint at more; corner radius at least 16dp.

## Scroll fields: accessibility
- Assistive tech must allow selecting or entering values and units, including manual entry.
- Always pair with keyboard input (a toggle or a separate text field).
- Inactive value targets are at least 48dp tall (they may extend past the container).
- Keys: Tab focuses; Space/Enter activates; Up/Down choose the adjacent value.
