# Lists

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Lists: overview
- Help people find an item and act on it. Order logically (alphabetical, numerical); keep items short and scannable; show icons, text and actions in a consistent format. Styles: standard or segmented.
- Dec 2025 (Expressive): new expressive list recommended for new designs (the baseline list remains), with standard or segmented styles, highlighted selection and flexible slots. Supported in MDC-Android and Compose.
- M2 → M3 baseline: new colors; consistent padding; item height set by the tallest element (56, 72 or 88dp); elements middle-aligned, but top-aligned at 88dp or taller, or with three or more lines.

## Lists: specs
- Variants:
  - Expressive (recommended): segmented style with round corners, highlighted selection, slots. On web it's built on top of the baseline list.
  - Baseline: square corners, standard colors; no longer recommended for new work.
- Configurations:
  - Standard or segmented style (visual only; behavior is the same).
  - One selection mode at a time: single-action (the whole item is one target), multi-action (primary plus secondary actions), single-select, multi-select.
  - Interactions: expand/collapse; swipe to reveal (Android Views only).
- Anatomy: container and label are required. Optional: overline, supporting text, trailing text, trailing icon, divider, leading avatar, leading icon, leading media (image or video).
- Slots (Design Kit; custom code you must build and maintain):
  - Three slots: leading, content, trailing. The content slot is the widest and sits in the middle; leading and trailing are narrower.
  - Leading: avatar, checkbox, icon, image, radio, switch, video thumbnail (plus a badge or larger image).
  - Content: label and supporting text, plus optional badge, icon, inline label or more text; avoid long lines.
  - Trailing: checkbox, icon, icon button, radio, switch, trailing text.
  - Badges in slots aren't supported on web.
  - Slots aren't accessible by default: follow list structure and interaction, standard padding, targets ≥ 48×48, and no interactive extras that make screen-reader navigation hard.
- One selection control per item, never several.
- Colors: surface container; on surface (label); on surface variant (supporting text, icons, trailing text); outline variant (divider); selected = primary container with on primary container.
- States: enabled, disabled, hovered, focused, pressed, dragged, for both default and selected items. Icon button height stretches to fill the item height.
- Shape morph on selection: unselected segmented items have 4dp inner and 16dp outer corners; selected items get 16dp all around.
- Baseline layout (one, two and three lines):
  - Labels and leading/trailing elements centered vertically, but top-aligned at 88dp or taller.
  - 16dp left padding for label and leading element; trailing element 16dp left and 24dp right padding.
  - Leading icon top-aligned with 8dp top padding (12dp at 88dp or taller).
  - Dividers have no padding above or below; full width 100%, or inset 16dp left and 24dp right.
  - Targets 48dp.
  - Configurations: leading avatar, image/thumbnail, video, icon, text-only, checkbox or radio, trailing checkbox, text or switch.

## Lists: guidelines
- Vertical groups of text, icons, images and controls tuned for reading; items can hold several actions (selection, icon buttons, overflow). Use for presenting or choosing discrete items (for example, picking a color with swatch, name and checkbox).
- Keep element positions identical across items for scanning; anchor and align content consistently.
- Text: label only, or label plus supporting text; either may wrap or truncate. Keep labels brief; supporting text 1–3 lines, truncated by screen size.
- Container: height set by the tallest element. With images, consider a content-based color scheme for the container (at rest or on interaction).
- Icons: a leading icon is a scanning cue related to the label. A trailing icon shows status (locked, pinned) and isn't interactive; use an icon button for trailing actions and selection controls for selection or settings.
- Media: leading avatar, image or video (videos can open a player or play inline). Anchor visuals at the leading edge, never centered. Avatars for people or entities can be circular or expressive shapes; products and videos use square or rectangular images.
- Multi-action items: emphasize the primary action area (larger) and order content by importance.
- Trailing text: meta details such as price, count, date.
- Selection controls at the leading or trailing end: checkboxes for multiple, switches for on/off, radio buttons for single.
- Gaps vs dividers: segmented gaps with filled items define groups in contained lists; reserve dividers for uncontained or complex lists that need stronger separation.
- Adaptive:
  - Line length 40–60 characters ideally (up to 120 on large screens, with more line height); adjust margins and type, or go multi-column; don't scale components without adjusting text length.
  - Compact: edge-to-edge lists, with items opening a detail page. Medium and expanded: list-detail side by side.
  - Larger screens can show more (supporting text, bigger images), change density and spacing, or swap the list for cards or a carousel.
- Selection modes (the selected state applies to the whole item, including its control):
  - Single-select: radio buttons; no multi-actions, no nested secondary actions, no checkboxes.
  - Multi-select: checkboxes or switches; no nested secondary actions, no radios.
  - Single-action: the whole item does one thing (often navigation); no nested actions, no persistent selection.
  - Multi-action: the primary action fills the leading and content area; 2–3 secondary actions (bookmark, menu) at the trailing end.
  - Non-interactive: information only.
- Interactions:
  - Expand/collapse items that contain child items (folder-like), using a container transform.
  - Swipe (Android): reveals buttons in mixed styles. The primary action is the last end-aligned option, and a full swipe triggers it, clearing the item. Always provide another way to reach hidden actions (for example, a more icon).

## Lists: accessibility
- People must be able to reach and select items. Never show selection by color alone; add a second cue (checkbox or radio, a leading or trailing icon, or a non-color style).
- Feedback: tap ripple; hover state; focus indicator on Tab, and Space or Enter acts.
- Swipe must have alternatives (tap, double tap, long press, a more icon).
- Focus:
  - Single-action lists: Tab lands on the first item, or on the selected item if there is one; arrows move; Space or Enter activates.
  - Multi-action lists: the item itself isn't selectable, only its actions. Tab goes to the first action; down/right arrows go to the next action or the next item's first action; up/left go back (from an item's first action to the previous item's last action).
  - Arrows wrap from the last item to the first and back. Tab also moves to the first or last item or out of the list.
- Labels: an item's label = its label text plus supporting text. Roles and states by platform:
  - Single-select: web uses a listbox container (labeled with the kind of selection) with option items, selected/not selected; Android Views and Compose use radio button, checked/not checked.
  - Multi-select: web uses listbox and option; Android uses checkbox, checked/not checked.
  - Compose applies the role to the whole item (no role when the list isn't selectable). In Android Views, the embedded control (checkbox, radio) carries the label and role by default.
