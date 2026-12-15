# Menus

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Menus: overview
- Temporary set of actions (use a toolbar for always-visible actions). Open from icon buttons, split buttons, text fields and more. Context menus act on a specific element (an image, selected text), usually opened by secondary click.
- Nov 2025 (Expressive): vertical menus recommended for new designs, with new shapes, standard and vibrant color styles, selection states, refined submenu motion, and gaps for flexible grouping on Android. The baseline menu remains available.
- From M2: new colors; dropdown and exposed dropdown are both simply "menu" (they differ only by what opens them).

## Menus: specs
- Vertical menus:
  - Layouts: standard, or grouped (with gaps or dividers).
  - Parts: container, menu items (text, optional leading icon, trailing icon, badge, trailing text, supporting text), optional label text for groups, gap, divider.
  - Colors: standard style is surface-based and lower emphasis; vibrant style is tertiary-based and more prominent, so use it sparingly.
    - Standard: surface container low container; on surface text; on surface variant icons and supporting text; selected item tertiary container with on tertiary container.
    - Vibrant: tertiary container container; on tertiary container content; selected item tertiary with on tertiary.
  - States: enabled, disabled, hovered, focused, pressed, active (parent item revealing a submenu). The active menu's corner shape morphs as focus moves between submenus.
- Baseline menu:
  - Parts: container, list items with leading and trailing icons and trailing text, dividers.
  - Colors: surface container; on surface text; on surface variant icons; selected surface container highest; outline variant dividers; state layer on surface at 8%.
  - Measurements:
    - Width 112–280dp; 4dp corners.
    - Items 48dp tall with 12dp side padding (with or without icon) and 12dp between elements; 24dp icons.
    - Labels centered vertically and start-aligned.
    - Dividers 1dp with 8dp above and below.
  - Opened from buttons, text fields, icon buttons or selected text.

## Menus: guidelines
- A temporary action set; takes less space than radio buttons or chips. Vibrant style sparingly. On web, menus can open submenus.
- Opened by selecting an element (icon, button, text field) or a specific gesture (right-click, press-and-hold). Typical uses: overflow, text-field dropdowns, select menus, context menus. They appear above all permanent UI.
- Group similar items with gaps or dividers:
  - Gaps are more expressive; keep their size fixed, use at most one or two, never in scrolling menus, and they're not on web.
  - Dividers are subtler; use them in scrolling menus, text-field dropdowns, and on web.
- Context menus open with secondary click (right-click, two-finger tap) and show item-specific actions.
- Items: label, leading or trailing icons, keyboard shortcuts. Items that only work under certain conditions appear disabled rather than removed (for example, redo).
- Slots for simple custom content (images, progress, color swatches) must stay accessible: same padding, 48×48 targets, one action per nested element. No buttons or switches inside items (it breaks keyboard and screen reader use).
- Placement: below, beside or over the trigger, relative to window edges; auto-repositions (left, right, above) to avoid clipping. Submenus open beside the parent item without overlap; they're best on large screens and not available in Compose.
- Adaptive: on compact, consider a bottom sheet instead (more room, longer labels). On medium and expanded, menus work best in context and can hold more items and submenus.
- Behavior:
  - Opens from buttons, split buttons, text fields, filter chips, selected text or images; direction depends on position (expands down near the top).
  - Enter/exit transition ties it to the trigger, which shows a pressed state; items ripple on touch. Dense desktop UIs may open menus instantly.
  - With a text field it becomes a combo box or autocomplete (highlight the nearest match or filter as typing).
  - Scrolls with a persistent scrollbar when items overflow (no gaps then).
  - The trigger icon doesn't change after a choice; it only shows pressed while open (also when opened by shortcut).
  - Single-select: choosing replaces the previous choice. Multi-select: stays open until dismissed.
  - Focus follows the hovered or focused submenu; the focused submenu's corners round more and the unfocused one rounds less.
  - Web-only density steps (0 to −3) reduce vertical padding.

## Menus: accessibility
- People must be able to open, move through, select in, and close menus with assistive tech.
- Selected items change shape and color by default (3:1 between selected and unselected); add another cue such as a checkmark.
- Slots follow the same restrictions as in guidelines (accessible, standard padding, 48×48 targets, one action per nested element).
- Focus goes to the first item on open. People exit by choosing an option, pressing Escape, tapping outside, or system back; where focus lands afterward depends on the app.
- Keys:
  - Tab focuses the menu.
  - Space or Enter opens a closed menu or submenu, or selects in an open menu.
  - Up/Down arrows open a closed menu, or move between items.
  - Left/Right arrows open or close submenus.
  - Typing a letter jumps to the next item starting with it.
  - Escape closes.
- Disabled items can be focused but not selected; dividers and gaps never take focus.
- An item's label equals its text. Roles: web menu item; Android Views and Compose a generic actionable element. Mark icons that accompany text as decorative to avoid double announcements.
