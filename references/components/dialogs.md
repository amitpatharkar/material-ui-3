# Dialogs

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Dialogs: overview and specs
- Ensure people act on information. Variants: basic and full-screen. Dedicated to a single task, possibly with related information; common for confirming high-risk actions (for example, deleting progress).
- From M2: new colors; more padding (larger radius and title); optional custom positioning for basic dialogs; bigger corner radius; larger, darker headline.
- Basic dialog:
  - Parts: container, optional icon, optional headline, supporting text, optional divider, action buttons, scrim.
  - Colors: surface container high; icon secondary; headline on surface; body on surface variant; actions primary; scrim.
  - Measurements:
    - 28dp corners; height dynamic; width 280–560dp.
    - 24dp padding all round; 16dp between icon and title and between title and body; 24dp between body and actions; 8dp between buttons.
    - Content centered when there's an icon, start-aligned otherwise; 24dp icon; 1dp dividers.
- Full-screen dialog:
  - Parts: container, header with close (X) icon, optional headline, text (confirm) button, optional divider.
  - Colors: surface container high; on surface text; primary action; on surface variant.
  - Measurements:
    - 0dp corners; width follows the container up to 560dp.
    - Header 56dp; start-aligned headline; 24dp close icon; 1dp divider.
    - Bottom action bar 56dp; 24dp top and side padding; 8dp between elements.

## Dialogs: guidelines
- A modal window in front of content for critical information or decisions; it blocks the app until confirmed, dismissed, or the required action is taken. Interruptive by design, so use sparingly; a dropdown menu is a gentler way to offer options.
- Use for prompts that block normal operation and critical info needing a task, decision or acknowledgement. For low or medium priority, use a snackbar (optional action, may auto-dismiss). Dialogs are high importance with a required action.
- Container and scrim: the container holds headline, text, buttons and list items; the scrim de-emphasizes what's behind.
- Headline: a brief, specific statement or question; no apologies, alarm words or vague "are you sure?". Can wrap to two lines or truncate. In full-screen dialogs, put long or variable (translated) headlines in the content area, not the app bar.
- Buttons:
  - Trailing-aligned, with the confirming action nearest the edge (mirrored in RTL) and dismissive actions before it.
  - Confirming actions may be disabled until a choice is made; dismissive actions never are.
  - At most two actions: one must be an acknowledgement; two must be confirm plus dismiss.
  - Side-by-side text buttons preferred; stacking fits longer labels, with confirm above dismiss.
  - Avoid a third action like "learn more" (it leaves the task unfinished); use inline expansion or give the info beforehand. Don't offer cancel when no clear action is proposed.
- Basic dialogs: urgent alerts, quick selections, confirmations; layouts include lists, date pickers and time pickers (pick, then OK).
- Full-screen dialogs:
  - For multi-step tasks (for example, creating a calendar event); the only dialogs other dialogs can appear over; reached from a FAB via container transform.
  - Use when there's keyboard input (form fields), changes aren't saved instantly, or nested dialogs open. Compact only; use basic dialogs on medium and expanded.
  - Save with a clear, specific confirm label (Send, Create; not Done, OK, Close); never disabled. Show an extra basic dialog only if saving fails.
  - Close (X), Cancel or Back dismiss; if there are unsaved changes, confirm discarding in a basic dialog. Never dismiss via the confirm button.
  - Field errors appear inline next to the field (text fields have built-in errors; add messages for checkboxes and radios). General errors (network) go in a basic dialog when confirm fails. Explain the cause and fix briefly, and show all errors at once.
  - Opening one resets perceived elevation so simple menus and dialogs can appear over it, covering the screen. The X is the only navigation in its app bar.
- Adaptive: full-screen on mobile can become a basic dialog on tablet. Medium: centered by default, but repositionable for ergonomics. Expanded: modal window over a scrim; custom positions allowed while keeping 56dp from screen edges.
- Behavior:
  - Appear with an enter/exit transition, unannounced (so use sparingly).
  - Hold focus until resolved; never obscured or partly off screen (except full-screen).
  - Avoid scrolling; if needed, the title stays pinned at the top and buttons at the bottom; dialog content doesn't scroll with the background.

## Dialogs: accessibility
- People must be able to open and close dialogs, complete any inputs inside, and scroll to reach all content.
- Dialogs interrupt screen reader flow, so reserve them for critical information; put non-critical info inline.
- On Android, keep headlines within four lines at 200% text size; if one truncates, offer one-tap access to the full text.
- Inner elements (text fields, type, buttons) follow their own accessibility guidance.
- Focus goes automatically to the first interactive element. Tab and Shift+Tab cycle forward and back within the dialog (wrapping); Space or Enter acts; Escape closes.
- The dialog's label is its title. On web, basic dialogs use the alert dialog role.
