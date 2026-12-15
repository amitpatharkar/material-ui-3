# Fab

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## FAB: overview
- For the single most common or important action on a screen. The icon must be clear. FABs stay on screen while content scrolls. Sizes: FAB, medium FAB, large FAB.
- May 2025 (Expressive):
  - Added medium FAB; small FAB no longer recommended; FAB and large FAB unchanged. Variants are now defined by size, not color.
  - Colors: new primary, secondary and tertiary styles; the old tonal styles were renamed to primary container, secondary container and tertiary container (same values); surface-colored FABs are no longer recommended.
- From M2: boxier shape instead of a circle (M2 was a circle with a constant shadow), dynamic color, a large variant.

## FAB: specs
- Parts: container, icon.
- Color pairs, all equally legible (choose by style): primary container with on primary container (default); secondary container; tertiary container; primary; secondary; tertiary (each with its on-color). Surface FABs are deprecated. With non-default colors, the state layer uses the icon color (for example, md.sys.color.primary).
- States: hover adds an 8% state layer and rises to elevation 4; focus and press add 10%. (Size and padding values are in the token module; baseline tokens cover only the deprecated small and surface FABs.)

## FAB: guidelines
- The most important action, in front of all content. Align left, center or right; above the navigation bar or nested in it.
- Sizes:
  - FAB (smallest): compact windows where other actions are present.
  - Medium FAB: recommended for most cases, best on compact and medium.
  - Large FAB: when the primary action must be prominent, best on expanded and larger.
- Not every screen needs one (for example, when images are the primary actions). Never more than one per screen.
- It can become an extended FAB on larger screens, or open a FAB menu when there are many related actions.
- Actions: constructive and primary (create, favorite, share, start a process), acting on the current screen or opening a new one. Not for minor or destructive actions (archive, trash), alerts or errors, limited tasks (cut text), or controls that belong in a toolbar (volume, font color).
- Container: square-ish, not covered by other elements such as badges, and with enough contrast against its surface.
- Icon: clear and simple (add, message, edit), filled rather than outlined; a tooltip on web hover; no notifications and no actions duplicated elsewhere on screen; no vague icons.
- Adaptive: bottom-right on compact and medium (reachable, rarely covers content); top-left (for example, in the navigation rail) on expanded so it's seen early. Medium FAB for mobile, large for tablet and large screens. It can live inside navigation components, but individual components such as cards never get their own FAB.
- Behavior:
  - Appears by expanding from its center (the icon can animate too); moves independently from content.
  - In screen transitions it disappears and reappears only if relevant to the new screen, in the same spot when possible.
  - Can expand into any surface through a container transform, or into a FAB menu.
  - Stays fixed while scrolling. An extended FAB can collapse to a FAB on scroll and expand again at the bottom.
  - When switching tabs it briefly disappears and returns (it isn't tied to a tab); it never slides with content.

## FAB: accessibility
- People must be able to reach and activate the FAB, and expand or collapse an extended FAB.
- Never disable a FAB; hide it if its action is unavailable. The icon needs ≥ 3:1 contrast with the container.
- Prioritize the FAB in focus order (on mobile, after the app bar and navigation bar, skipping other content). A tooltip on focus is supported on web.
- Placement for screen reader reach: upper left on expanded (test it with users); lower right or trailing on compact and medium. On web it may partly overlap an actionable element, but never hide that element's focus indicator entirely.
- Tab focuses the FAB; Space or Enter performs the action. The label describes the action ("compose a new message"), not the icon.
