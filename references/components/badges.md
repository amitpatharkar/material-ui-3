# Badges

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Overview
- Show a label or number. Two variants: small (a dot) and large (with content). Anchored inside the icon's bounding box at its upper trailing corner. At most 4 characters, including "+". Keep the default colors. Available in Flutter, Compose and MDC-Android, not web. Differs from M2 in new color mappings that work with dynamic color.

## Specs
- Used on navigation bar and navigation rail items (inactive or active, with or without labels).
- Colors: error container with on error content.
- Measurements:
  - Small badge: 6×6dp with 3dp corner radius; offset 6×6dp from the icon's top-trailing corner to the badge's bottom-leading corner.
  - Large badge: 16dp tall, 16dp wide for one digit, up to 16×34dp at maximum characters; 8dp corner radius; offset 14 (vertical) × 12 (horizontal) dp; 4dp padding around the text.

## Guidelines
- Badges show a notification, count or other status for a navigation destination, at the trailing edge of icons inside components such as navigation bar, rail, app bars and tabs. Hide the badge once the destination is selected (navigation bar).
- Small badge: a dot for an unread or new status (shape only). Large badge: a number or short status in a container.
- The container stays anchored inside the icon box and grows in width as the count grows. Don't move it arbitrarily or cover the icon; do mirror it for RTL.
- Keep default colors; any custom colors need ≥ 3:1.
- Large badge text: up to 4 characters including "+"; truncate rather than let it clip or collide.
- Placement: large badges where there's room (navigation rail); small badges in tight spaces (app bars, near screen edges). If text or another element follows the icon, put the large badge at the trailing edge or use a small one.

## Accessibility
- People should hear counts and labels and be able to act by selecting the destination. Unread-notification badges disappear once selected.
- The badge label is announced after the destination name: numeric badges read their number; dot badges announce a new notification.
