# Tooltips

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Tooltips: overview, specs, guidelines
- Add context to a button or element. Variants:
  - Plain: describes icon-button elements or actions.
  - Rich: more detail, such as a feature's value; optional title, link and buttons.
  - From M2: new colors; rich tooltips have rounder corners.
- Plain specs: container and supporting text; colors inverse surface with inverse on surface; minimum height 24dp; 8dp padding.
- Rich specs:
  - Parts: optional subhead, container, supporting text, up to two text buttons.
  - Colors: surface container, on surface variant text, primary buttons.
  - Padding: 12dp top, 8dp bottom, 16dp sides.
  - Configurations: subhead plus text with 0–2 buttons, or text with 1–2 buttons.
- Usage:
  - Plain: label elements without text (icon-only buttons, fields). Not needed when a visible label already exists. Brief and single-line, not a pile of information.
  - Rich: longer definitions or explanations, extra info and actions, new features. Never hide critical information in a tooltip (use a dialog).
  - Subhead: one line summarizing the message; important when the tooltip appears automatically (for example, on page load).
  - Buttons: short and relevant, side by side rather than stacked.
- Placement:
  - Plain: directly above the element, 4dp from a visible boundary (such as a button) or 8dp from text without one. Inside app bars, it appears below at the same distance.
  - Rich: bottom-right of the element by default, shifting in 8dp steps to stay on screen, never covering the parent. On desktop it may center below and stay visible while the pointer moves within the target.
- Behavior:
  - Shown on hover (desktop) or long-press (mobile). Transient tooltips disappear 1.5s after leaving the target. Only one at a time (a new one closes the old).
  - Persistent rich tooltips open on click or tap, or on page load to explain a new feature, not on hover. They stay until the person interacts elsewhere. Don't attach them to icon buttons.

## Tooltips: accessibility
- People should receive tooltip messages and open tooltips with a keyboard or switch.
- Tooltips without required actions stay long enough to read (plain ones linger briefly after the cursor leaves).
- They can appear on hover or focus of actionable elements (buttons, navigation rail), but must not hide crucial information. Rich tooltips can also open on selection.
- Containers must not block important information or actions. Focus inside a rich tooltip moves top to bottom through its interactive elements (parent element, inline link, text button) and is never trapped; people can continue linearly through the page.
- Keys: Tab moves to a button inside, if any; Space or Enter activates.
- Role: tooltip (or equivalent). Label inner elements by their own guidance.
