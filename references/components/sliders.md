# Sliders

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Sliders: overview
- Variants: standard, centered, range. Five sizes, horizontal or vertical, optional inset icon. Show the full value range; changes take effect immediately.
- May 2025 (Expressive; MDC-Android and Compose):
  - "Continuous slider" renamed "standard slider"; the discrete slider became the "stops" configuration.
  - Added vertical orientation, an inset icon (standard only), and sizes XS (previous default), S, M, L, XL.
- Dec 2023 refresh (better non-text contrast):
  - Added the centered configuration and range selection.
  - New track and handle shapes that change when selected; the handle narrows when pressed; tracks reshape near edges.
  - Refreshed colors, a stop indicator, larger value labels, a vertical bar handle; centered sliders start from the middle.
- From M2: new colors and dynamic color (M2 used a round handle with a small label when pressed).

## Sliders: specs
- Variant status:
  - Standard: formerly "continuous".
  - Centered: was web-only in M3; now everywhere.
  - Range.
  - Discrete: now the "stops" configuration.
- Configurations:
  - Inset icon: off by default.
  - Orientation: horizontal (default) or vertical.
  - Size: XS is the default. S, M, L and XL are presets in MDC-Android; elsewhere, use them by swapping md.comp.slider.xsmall… tokens.
  - Stop indicators: off by default.
  - Value indicator: off by default.
- Parts: handle, active track, inactive track. Optional: value indicator, stop indicators, inset icon.
- Colors:
  - Value indicator: inverse surface with inverse on surface.
  - Active track and handle: primary, with on primary for stops and icons on it.
  - Inactive track: secondary container, with on secondary container for stops and icons on it.
- States: enabled, disabled, hovered, focused, pressed.
- Measurements by size (XS / S / M / L / XL):
  - Track height: 16 / 24 / 40 / 56 / 96dp.
  - Handle height: 44 / 44 / 52 / 68 / 108dp; handle width 4dp at every size.
  - Track corner radius: 8 / 8 / 12 / 16 / 28dp.
  - Inset icon: none on XS and S; 24dp on M and L; 32dp on XL.
  - Value label container: 44dp tall × 48dp wide.

## Sliders: guidelines
- Pick a value along a track (volume, brightness, filter intensity); icons or labels can show a numeric or relative scale. Changes apply live as the handle moves.
- Variants:
  - Standard: one value, starting from zero or the start of a sequence.
  - Centered: positive/negative range with zero or the default in the middle.
  - Range: two handles for min and max. Keep range sliders horizontal (vertical adds too much cognitive load).
- Track: the active part runs from the minimum to the handle (between the handles for range); the inactive part is the rest. Values increase left→right in LTR, reversed in RTL.
- Handle: moves to choose a value; two for range; changes shape when pressed or dragged.
- Value indicator: appears while the handle is pressed or dragged (one at a time on range sliders); not needed if the value is shown elsewhere. A separate text field can replace it, kept in sync both ways and next in tab order.
- Stops: show allowed values and the handle snaps to the nearest; avoid too many. Every slider has an end stop on the inactive track for 3:1 contrast (removable if the track already has it). Icons or text at the ends (minus/plus) can mark the range instead.
- Orientation: horizontal or vertical as suits the use.
- Inset icon: only on M, L or XL standard sliders (track ≥ 40dp), showing what's controlled. It moves to the inactive track when the active part is too short; consider swapping the icon at zero (volume → mute). Never on centered or range sliders (obscures the start).
- Sizes (track thickness): XS 16, S 24, M 40, L 56, XL 96dp. Active and inactive tracks are always equal. Larger sizes give bigger targets and emphasis; XL only for hero moments where the slider is the main element.
- Behaviors: drag (smooth, or snapping to stops); tapping the track jumps the handle there (or to the nearest stop); keyboard: Tab to the handle, arrows step by one value or stop, Space + arrows by a larger interval.

## Sliders: accessibility
- Feedback: on tap or drag the handle narrows and the value shows; with a cursor, the cursor changes on hover and the handle narrows while dragging.
- Focus lands directly on the handle. Keys: arrows ±1 value/stop; Space + arrows ±1 interval/stop; Home and End jump to the minimum and maximum.
- Mark the inactive track's end with 3:1 contrast via an end stop or end icons.
- The label matches the adjacent text, with the slider role (read as text then role when linked); any icon buttons outside the slider use the button role.
