# Text Fields

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Text fields: overview
- Fields must look interactive. Variants: filled and outlined. Make the state (empty, filled, error and so on) obvious at a glance. Keep labels and errors short and actionable. Fields are common in forms and dialogs. From M2: new color mappings and dynamic color.

## Text fields: specs
- Filled field:
  - Parts: container, optional leading icon, label (resting inside when empty, floating when populated), optional trailing icon, focused active indicator, caret, input text, optional supporting text, enabled active indicator.
  - Colors: surface container highest container; on surface variant label, icons, supporting text and indicator at rest; primary for the focused indicator, focused label and caret; on surface input text.
- Outlined field:
  - Parts: same, with an outline instead of a fill and indicator.
  - Colors: outline at rest; primary when focused; other roles as in the filled field.
- States: enabled, focused, hovered, disabled, each for empty and populated fields. Error states: enabled, focused, hovered, empty and populated. The error message sits below as supporting text until fixed.
- Measurements, both variants:
  - 56dp container and target height; empty label vertically centered.
  - Filled: 8dp top and bottom padding.
  - Side padding 16dp without icons, 12dp with icons; 16dp between icon and text; icons vertically centered.
  - Supporting text and character counter sit 4dp below, with 16dp between them.
  - Outlined: 4dp padding around the floating label where it cuts the outline.
- Configurations: supporting text, leading or trailing icon or both, prefix, suffix, multi-line.

## Text fields: guidelines
- Use when people type text into the UI (contact or payment details, for example).
- Choosing a variant: filled and outlined work the same.
  - Outlined has less emphasis, which suits dense forms.
  - Pick by app style, by UI goals, and by which is most distinct from buttons and the surrounding content.
  - Both can appear in one UI, but only in separate regions, never mixed within one form.
- Containers: they make fields discoverable through contrast. A fill plus a stroke (all around, or bottom edge only) whose color and thickness change when active. Outlined fields are fully rounded; filled fields round only the top corners.
- Labels:
  - Every field needs one, aligned with the input text and always visible: it moves from the middle to the top on focus.
  - Never truncated, never multi-line.
  - A field can skip its own label if a separate adjacent label (aligned to the container's leading edge) states its purpose.
- Required fields: add an asterisk to the label, and explain it in supporting text or a single note at the top of the form. Mark every required field; if required text uses a color, give the asterisk the same color.
- Input modes:
  - Single-line: text scrolls horizontally; not for long answers.
  - Multi-line: starts at one line and grows, pushing content down.
  - Text area: fixed and taller, scrolls vertically, invites long answers; preferred on web over multi-line; must fit a mobile screen.
- Prefix (for example, a currency symbol) and suffix (unit, email domain, grading scale).
- Supporting text: ideally one line (may wrap), shown always or only on focus. Add a character or word counter (used/limit) when there's a limit.
- Errors:
  - Validating fields replace supporting text with error text, to avoid layout shifts (never show both).
  - Describe how to avoid the error, or the most likely one if several are possible.
  - Leave enough spacing for errors that wrap.
  - An error icon is strongly recommended as a second, non-color cue.
- Icons (optional; they swap sides in RTL):
  - Signifiers that can be tappable (a calendar opening a date picker).
  - Valid or error marks (help colorblind users).
  - Clear button, only when there is input.
  - Microphone for voice input.
  - Dropdown arrow for a nested selection.
  - 24dp-tall images (for example, a card brand).
- Read-only fields: styled like regular fields and clearly labeled read-only.
- Adaptive: flexible container sizes with minimum and maximum values for margins, padding and width. Full width is fine on compact; on medium and expanded, bound fields with flexible margins or containers. Never stretch a field across a large screen.
- Density: dense fields help scanning, but don't make them dense by default (it drops targets below 48×48 CSS px); offer opt-in density with ≥ 48px controls.

## Text fields: accessibility
- Assistive tech must let people reach and activate fields, enter text, hear supporting and error text, and reach interactive icons.
- Outlined containers need at least 3:1 contrast between the outline and the background.
- Tab moves focus to non-disabled fields.
- Labeling:
  - The accessibility label equals the visible label; the reader says the UI text, then the role.
  - Interactive trailing icons state their function (a visibility toggle reads "Show password" or "Hide password"). Non-actionable icons are labeled plainly (an error icon is "Error").
  - Prefix and suffix get labels with unique ids (for example, the currency name).
  - Errors use the "alert" role. When both texts exist, supporting text is read first, then the error.
  - The counter is labeled "character count" and conveys the limit.
  - Supporting text has its own label.
  - A required field's label includes the asterisk.

# Scroll fields (Expressive, new)
