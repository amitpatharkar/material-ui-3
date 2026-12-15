# XR (Android XR)

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## XR: design overview
- Use depth to build believable spaces; map gaze and gestures to real-world expectations; group UI on floating spatial panels; design for comfort (avoid motion sickness and strain); give feedback through spatial audio, haptics and visuals.
- Home space: the app runs beside others with the real world visible, and spatial components aren't available. Full space: immersive, with spatial capabilities.
- Principles: familiar Material components (menus gain elevation in 3D); comfort (content centered in view, designed for seated, standing and reclined postures); embrace depth (elevation, 3D models viewable from all angles); accessibility (system assistive tech, large targets, multimodal input, legible text on any background; icon buttons use a 56dp target with a 4dp offset).
- XR-adapted components: app bars, dialogs, navigation bar, navigation rail, toolbars.
- Terms:
  - 3D models.
  - Field of view: what is visible without turning the head.
  - Full space and home space.
  - Orbiters: floating controls for spatial panels; full space only.
  - Passthrough: apps blended with the physical room.
  - Spatial elevation: lifting a component forward on the Z axis.
  - Spatial environments: 360° virtual worlds.
  - Spatial panels: containers for UI and content; full space only.

## XR: layout
- Layouts extend into the world, accounting for Z depth, viewing distance and field of view. Headsets can fully replace the real world.
- Spatial panels are the basic unit (full space only); they anchor 3D models and orbiters.
  - Default launch: 1024×720dp, 1.75m away, 32dp corner radius. No minimum size; maximum 2560×1800dp. Panels keep a predictable position when switching to home space.
  - Comfort: vertical center about 5° below eye level; primary content within the central 41° of view.
  - Panels scale with distance and M3 components reflow to stay legible. Movement limits: depth 0.75m minimum, 5m maximum.
  - Several panels can be arranged flat (side-by-side comparison), curved (immersive media, wide dashboards) or arbitrarily (multitasking).
- Orbiters hold navigation that must stay reachable without covering content; Material XR components become orbiters automatically (for example, the navigation rail).
- Spatial elevation uses real depth instead of shadows: active items come forward, background recedes; layers can physically separate (for example, a scrim floating a few centimeters behind a dialog).
- Anchoring in passthrough: world-locked (fixed to a place, such as a player on a table). Avoid head-locked UI; use lazy follow (UI drifts gently after the person).
- Standard surface tokens handle contrast automatically: bright rooms get dimmed behind panels, and virtual environments adapt the panel lighting. Use bright, high-contrast colors.

## XR: interaction
- Switch freely among hands, eyes, voice and controllers. Gestures should be easy to learn, familiar (press, pinch, swipe) and comfortable when repeated; essential actions work one-handed; avoid big repetitive arm motions.
- The system navigation menu is always available: back, launcher (home), recents.
- Multimodal input:
  - Hand tracking: direct (touch, grab, push within reach) or ray-based (point a ray at distant items, pinch to select).
  - Eye tracking: gaze and dwell; looking at an item triggers hover.
  - Voice: dictation and commands (open settings, go back).
  - Mouse and keyboard for precision and heavy text work.
  - 6DoF (six degrees of freedom) controllers for games and complex 3D manipulation.
- Motion comfort (avoid a mismatch between vision and balance): standard easing with long durations; a stable horizon; minimal continuous motion (teleport or jump instead); vignetting or tunnel vision while moving.
- Feedback (virtual objects have no physical resistance):
  - Visual: hover icons, focus indicators, ripples, labels, elevation or highlight for targeted items.
  - Spatial audio, such as a click positioned at the pressed button.
  - Controller haptics that people can switch on or off.

## XR: accessibility
- People should be able to navigate and interact with their preferred input, understand the space and select targets, and adjust for posture and comfort.
- Work with system features: TalkBack, voice-to-text, live captions, dwell control, magnification, color inversion and correction.
- Text: body text ≥ 14dp; high contrast; standard background roles (such as surface container) so dimming happens automatically; light and dark themes.
- Physical: actions possible with one hand, voice or eyes (never require two hands); seated, standing and reclined use; recenter and pull-closer options.
- Targets: ≥ 56×56dp target with a visual of ≥ 48×48dp, 4dp offset, no overlapping targets; targets and icons scale with their container or label.

## XR components: overview
- Adapted components: app bars, dialogs, navigation bar, navigation rail, toolbars. Behavior and placement change from 2D to 3D (for example, a dialog spatially elevated above panels). XR guidance targets designers; check the design kit for what's implemented in code.

## XR app bar (orbiter)
- One app bar orbiter type, based on the small app bar, center- or left-aligned. Parts: container, headline, leading icon, trailing icons.
- Elevated color options: surface container, surface container high, surface container highest; it floats above the panel on Z.
- Full space only; in home space use a regular app bar in the content plane.
- Global context (normal): centered at the top of the app and anchored through layout changes. Local context (rare): centered at the top of a single panel, holding only actions for that panel. Usually one orbiter; multiple only when clearly more usable.
- Placement: offset 20dp from the panel, or inset by overlapping up to 12dp (never more) without covering content. Stay within the width of nearby panels and the person's field of view. Default centered, but can align left or right (ergonomics, RTL). In local context it may match its panel's width; test that it stays in view.
- Accessibility follows standard app bar guidance (XR guidance is still evolving).

## XR dialogs
- Spatial (elevated) dialogs are full space only; home space follows normal dialog guidance.
- Color: surface container high or highest (not yet automatic in Compose). The dialog must be the most elevated, highest-colored element (no other element above its color), with a scrim that blocks other input.
- Basic dialogs only (keeps the action in view); no full-screen dialogs in XR.
- Motion: scales uniformly with a fade in/out; the scrim only fades. It rises to the highest resting Z level while active and returns after; the scrim stays at content level. Standard easing with long durations.
- Placement: highest resting level at a comfortable distance; centered in view. Without head tracking, center on the app content; with tracking, lazy follow keeps it centered until acted on. Placement can adjust for ergonomics and RTL.

## XR navigation bar (orbiter)
- Parts: container, icons, active indicator, optional small/large badges, labels. Elevated colors: surface container, high, highest, or tertiary container. Full space only (home space uses the normal bar).
- Global context (default): centered at the bottom of the app, anchored. Local context (bottom of one panel) only if every item affects that panel alone.
- Placement: offset (20dp gap) for app-wide navigation; inset for panel-specific actions, overlapping about 12dp and never more than half the bar's height. No wider than the adjacent panels. Always at the bottom of the panel within immediate view (the top is for app bars); can adjust for ergonomics and RTL.

## XR navigation rail (orbiter)
- Variants: contained FAB rail (compact, matches baseline) or spatialized FAB rail (the FAB becomes its own orbiter for more emphasis, placed about 20dp above or below the rail, within panel height).
- Parts: container, active indicator, icons, labels, badges, optional FAB and menu icon. Colors: surface container with tertiary FAB; surface container high or highest with tertiary-fixed-dim FAB; tertiary container with primary FAB.
- Global only: centered on the app's left or right edge, anchored. Never local or between panels (hard to find); for layouts spanning more than two panels, consider a navigation bar orbiter.
- Placement: offset 20dp for global use; inset overlap about 12dp, never more than half the rail's width. Align to the top or center of panels, no taller than adjacent panels; adjustable for ergonomics and RTL.

## XR toolbar (orbiter)
- One type based on the floating toolbar, horizontal or vertical; parts are the container and placed components. Colors: surface container, high, highest, or tertiary container. Full space only.
- Local context recommended (centered at the bottom of the panel it controls, moving with it); global (bottom of the app) is less common.
- More than five items: expand/collapse within the panel's bounds, or split into several toolbars. Multiple toolbars only rarely.
- Placement: offset 20dp or inset 12dp (no more overlap); stays within the panel's horizontal and vertical bounds; aligns center, left, right, top or bottom depending on orientation; adjustable for ergonomics and RTL. Never place a vertical toolbar between panels.
- Accessibility for all XR components follows the corresponding standard component guidance (XR accessibility guidance is still evolving).
