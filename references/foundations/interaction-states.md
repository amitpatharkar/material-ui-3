# Interaction: gestures, inputs, selection, states

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Interaction: gestures
- Elements respond in real time. Types: tap (navigate/interact), double tap (zoom), long press (more functions, e.g., select list item), scroll and pan, swipe (switch peer views like tabs, reveal/complete actions on list items), predictive back (Android: swipe from edge previews previous destination, person can commit or cancel; supported by bottom sheet, navigation bar, navigation rail, search bar, side sheet), drag (move elements, slide surfaces, reorder), pick up and move (long press + drag), pinch (scale, e.g., photo to full screen), compound gestures (pan + pinch on maps).

## Interaction: inputs
- Support touch, keyboard, mouse, stylus on all devices (phone, tablet, foldable, TV, laptop, desktop, XR).
- Mouse features: left/right click, wheel, extra buttons; trackpad: clicks, gestures, haptics; keyboard: replaces virtual keyboard, media and modifier keys.
- Expected behaviors: movement shows cursor (on any device); primary click gives same feedback as touch (ripple/pressed); secondary click opens context menu; hover changes component state and shows tooltips; highlight allows text selection; wheel / two-finger drag scrolls vertically and horizontally; pinch zooms; physical keyboard hides/shows the on-screen keyboard.
- Cursors: pointer by default; hand for links and linked images; resize arrows on resizable edges; I-beam over text (click places caret, double selects word, triple selects paragraph, click elsewhere deselects). Mouse/stylus selection uses single-color highlight without touch handles; touch selection always shows touch handles; mouse/stylus on touch devices still gets I-beam + context menu. Stylus usually no cursor unless showing tool size/shape.
- Scrolling scrolls only the pane under the cursor; touch-drag in text scrolls, mouse-drag selects; horizontal scrolling via wheel/two-finger (e.g., carousels).
- Physical keyboard: everything the virtual keyboard does and more; hide virtual keyboard when attached, show when removed. Enter performs primary action (send); Space (or media keys) plays/pauses; Tab follows logical order (left→right, top→bottom) with a visible ring focus indicator; Escape dismisses modals (menus, dialogs, sheets), clears focus indicators, removes the text caret without deleting text.

## Interaction: selection
- Shown by surface color change, check mark, checkbox, or a combination; whole component or parts can be selected; via tap, cursor, keyboard, voice.
- Components with selection: cards, checkboxes, chips, data tables, icon buttons, list items, menu items, pickers, radio buttons, segmented buttons, sliders, switch.
- Active-indicator components (exactly one selected at a time; indicator color/shape varies): navigation bar, navigation drawer, navigation rail, tabs.
- Touch: enter selection mode by long press (or two-finger touch) or a shortcut like tapping the avatar; tap more items to add; exit by deselecting all or a toolbar action. Long press + drag selects batches — unless that gesture already means pick-up-and-move (e.g., cards).
- Desktop click: checkboxes always visible when selection is the primary task; otherwise reveal a checkbox on hover, and show all checkboxes once one item is selected.

## Interaction: states (overview)
- Each state uses two visual indicators for accessibility; states can combine (e.g., selected + hover); apply consistently.
- States: enabled (interactive), disabled (inoperable), hover (cursor over), focused (keyboard/voice highlight), pressed (tap), dragged (press and move).

## Interaction: state layers
- A semi-transparent overlay showing state via opacity; covers whole element or a circle; only one at a time.
- Color = the content color (the "on" color of the container, from icon, or label if no icon); e.g., secondary container with on-secondary-container content → overlay in on-secondary-container; surface container with primary content → overlay in primary.
- Layer order: container → state layer → content.
- State layer size 40dp within a 48dp target (for icon-sized elements).
- Opacities: hover 8%, focus 10%, press 10%, drag 16%.

## Interaction: applying states
- Enabled: the component's default styling.
- Disabled: shown with color change and lower elevation; exempt from contrast rules. Used by actions, selection and input components (buttons, cards, checkboxes, chips, list items, radios, switches, text fields, icon buttons, segmented buttons). Not used by app bars, badges, dialogs, FABs, menus, navigation bar/drawer/rail, sheets, tabs, tooltips. If a FAB's action is unavailable, hide the FAB instead. Disabled items can't be focused, dragged or pressed, and show no hover or other state layers. A layout can have any number of disabled items.
- Hover: low-emphasis overlay on the whole component, a part, or a circle; fades in and out. Applies to actions, selection and inputs (buttons, cards, checkbox, chips, date/time pickers, list items, slider, switch, text fields, FAB, icon button, segmented). Not to app bars (only their actionable children), badges, dialogs, menus, navigation, sheets, tabs. Can combine with focus, activated, selected, pressed; only one hovered element at a time.
- Focused: higher-emphasis overlay plus a ring-shaped keyboard focus indicator when reached with Tab or voice. Applies to all interactive components, with the same groups as hover. Not to app bars as a whole, badges, banners, cards as containers, dialogs, navigation, sheets. Combines with hover, activated, selected; only one focused element at a time.
- Pressed: high-emphasis ripple overlay on the whole component, a part, or a circle; some components (buttons, cards) also rise in elevation. Applies to actions, selection and some containment; not to app bars as a whole, badges, bottom navigation, dialogs, menus, sheets, tabs. Combines with other states; only one pressed element at a time.
- Dragged: low-emphasis overlay, and optionally raised elevation (list items, chips, cards). Applies to cards, chips, list items, sliders. Not to buttons, app bars, badges, dialogs, menus, navigation (fixed-position components never drag). Starts on touch-and-hold; only one dragged element at a time.
