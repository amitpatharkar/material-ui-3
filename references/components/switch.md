# Switch

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Switch
- Overview: for items in a list that are controlled independently (not radios); the standard control for settings; on/off must be obvious at a glance. From M2: more accessible visuals; colors that meet non-text contrast and support dynamic color; optional icon in the handle; taller, wider track (M2's handle overhung the track).
- Specs:
  - Parts: track, handle (formerly "thumb"), optional icon.
  - Colors: unselected track surface container highest with an outline border and an outline handle; selected track primary with an on primary handle and an on primary container icon. Label on surface; supporting text may use on surface variant.
  - States: enabled, hovered, focused, pressed, disabled.
  - Track 52×32dp with a 2dp outline, fully rounded.
  - Handle: 16dp unselected, 24dp unselected with an icon, 24dp selected, 28dp pressed; fully rounded.
  - State layer 40dp; target 48dp; icon 16dp.
  - Configurations: no icons; icon only when selected; icons in both states.
- Guidelines:
  - For settings and standalone binary choices (on/off, true/false) that apply immediately without saving.
  - Not for opposing options (list view vs map view → connected button group); not a substitute for a call-to-action button; not for multiple options needing a save (use checkboxes); single choice from a list → radios.
  - Handle icons must clearly mean on or off (checkmark vs X), not ambiguous symbols (moon, edit).
  - Always pair with an inline label describing what turns on; keep it short; never put text inside the switch (too small, use an icon instead).
  - Usually stacked, as on settings screens.
  - Toggling slides the handle across the track and enlarges it when on; the effect is immediate.
- Accessibility:
  - The handle grows on tap, drag, hover (in both states) and click as feedback.
  - Don't apply density by default (48×48 CSS px rule; opt-in density controls ≥ 48×48).
  - Focus lands on the handle (Tab); Space or Enter toggles.
  - Label from the adjacent text, then the role. Make ambiguous labels more descriptive (for example, the visible "Photo album" becomes "Photo album access"), ideally by improving the visible text.
