# Motion

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## How it works (motion physics, May 2025, M3 Expressive)
- A physics (spring) system replaces the older easing-and-duration system. Availability: Jetpack Compose (components and tokens); MDC-Android (tokens only, not yet built into components); web compatible through spring-mimicking curves; Flutter not yet available.
- Two preset schemes:
  - Expressive: Material's opinionated default, recommended for most uses, especially hero moments and key interactions; it overshoots and bounces.
  - Standard: functional with minimal bounce, for utilitarian products; eases into place.
  - Custom schemes are possible; products can swap schemes for key moments.
- Springs are defined by stiffness, damping and initial velocity. One spring serves transitions, button effects and gestures, handles interruptions and retargeting naturally, and keeps motion consistent. All component motion runs on two tokens: expressive fast spatial and expressive fast effects.
- Spring tokens (Compose, MDC-Android) come in two types × three speeds:
  - Spatial: position, rotation, size, corner radius; overshoots.
  - Effects: color, opacity; no overshoot.
  - The scheme is set at the product level, not in the token name (for example, md.sys.motion.spring.fast.spatial), so the scheme can change without retokenizing.
- Speeds:
  - Default: partial-screen motion (bottom sheet, expanded rail; effects such as rail content opacity).
  - Fast: small components (switches, buttons; switch handle color).
  - Slow: full-screen motion and full-screen content refresh.
  - Actual values adapt per device class (wearable, phone, tablet) while keeping the relative order.
- 21 Compose components use the physics system by default; apply spring tokens to custom components.
- Customization levels:
  1. Use the expressive or standard scheme.
  2. Build a custom MotionScheme object (Compose) returning different AnimationSpecs (for example, extra-stiff or very soft FAB menu motion).
  3. Swap schemes for specific elements by overriding the CompositionLocal.

## Specs (cross-platform)
- Compose: built-in components and spring tokens. MDC-Android: spring tokens. Web: use springs if possible, otherwise curves that mimic them for animations without gestures or interruptions.
- Spring composite tokens combine damping and stiffness. Easing, duration and path tokens belong to the legacy system. (Exact damping/stiffness values were in the token module and not captured as text.)
- Web conversion (cubic-bezier, duration):
  - Expressive spatial: fast (0.42, 1.67, 0.21, 0.90) 350ms; default (0.38, 1.21, 0.22, 1.00) 500ms; slow (0.39, 1.29, 0.35, 0.98) 650ms.
  - Expressive effects: fast (0.31, 0.94, 0.34, 1.00) 150ms; default (0.34, 0.80, 0.34, 1.00) 200ms; slow (0.34, 0.88, 0.34, 1.00) 300ms.
  - Standard spatial: (0.27, 1.06, 0.18, 1.00) at fast 350ms, default 500ms, slow 750ms.
  - Standard effects: same as expressive effects (150/200/300ms).
- Legacy easing and duration tokens remain as a fallback and are currently used for transitions.

## Easing and duration (legacy; still used for transitions, no longer maintained)
- Easing sets how motion speeds up and slows down (a curve); duration sets total time. Without easing, motion looks mechanical. Compared with M2, M3 easing launches quickly and lands very softly, with slightly longer durations.
- Default pairings:
  - Emphasized, 500ms: begins and ends on screen.
  - Emphasized decelerate, 400ms: enters the screen.
  - Emphasized accelerate, 200ms: exits the screen.
  - Standard, 300ms: on screen.
  - Standard decelerate, 250ms: enters.
  - Standard accelerate, 200ms: exits.
- Emphasized is recommended for most transitions. Standard is for small, quick utility transitions, and is the fallback where emphasized isn't supported (iOS, web CSS).
- Type by relation to the screen:
  - On-screen moves: emphasized (fast start, gentle stop).
  - Entering: emphasized decelerate (starts at peak speed, comes to rest).
  - Permanent exit: emphasized accelerate (starts at rest, leaves at peak speed, so it feels unrecoverable), for example a bottom sheet leaving.
  - Temporary exit: emphasized (comes to rest just off screen, so it feels retrievable), for example a drawer.
- Duration: neither jarring nor sluggish. Scale with area covered (small ≈ 200ms, large ≈ 500ms). Exits and collapses are shorter (they need less attention); entering or persistent elements are longer to draw focus.

## Easing and duration tokens
- Emphasized: md.sys.motion.easing.emphasized. Android uses a path interpolator (M 0,0 C 0.05,0 0.133333,0.06 0.166666,0.4 C 0.208333,0.82 0.25,1 1,1); CSS and iOS have none (use standard); Flutter: easeInOutCubicEmphasized.
- Emphasized decelerate: cubic-bezier(0.05, 0.7, 0.1, 1.0). Emphasized accelerate: (0.3, 0.0, 0.8, 0.15).
- Standard (0.2, 0.0, 0, 1.0); standard decelerate (0, 0, 0, 1); standard accelerate (0.3, 0, 1, 1).
- Platform forms: Android PathInterpolator, Flutter Cubic, iOS control points, CSS cubic-bezier; an After Effects easing panel is also offered.
- Durations:
  - Short1–4 = 50/100/150/200ms: small utility transitions, for example selection controls at 200ms with standard easing.
  - Medium1–4 = 250/300/350/400ms: medium areas, for example a FAB expanding into a sheet at 400ms emphasized.
  - Long1–4 = 450/500/550/600ms: large expressive transitions, often emphasized, for example a card to full screen at 500ms.
  - Extra-long1–4 = 700/800/900/1000ms: rare ambient changes without user input, for example carousel auto-advance at 1000ms.

## Transition patterns (currently on legacy easing; will move to physics)
- Transitions link elements or screens and help people understand how the app works; they should be the top motion priority. There are six patterns:
  - Container transform: an element morphs into its detail view through a persistent container or hero element. This gives the strongest relationship between states and is the most expressive. Used with cards, lists, image galleries, search boxes, sheets, FABs and chips, both between full screens (card or list item to detail, search to full screen) and within a screen (search expanding, FAB keeping its container and icon, a sheet expanding).
  - Forward and backward: moving between consecutive hierarchy levels (inbox to thread) with a horizontal slide. Android adds a fade to cut motion distance; iOS uses parallax (background moves slower). Used with lists, cards, buttons, links.
  - Lateral: moving between peers (tabs, carousels, galleries). Elements slide together with no fade or parallax, which signals a peer relationship and that swiping works.
  - Top level: switching top-level destinations (navigation bar, rail, drawer). A quick fade out, then fade in, with no grouping or persistent elements because the destinations are unrelated.
  - Enter and exit:
    - Within the screen (FABs, dialogs, menus, snackbars, time pickers, tooltips): on Android, components expand or collapse along one axis without scaling or Z motion (scale implies an elevation change, which conflicts with M3's flatter model); on iOS they scale up uniformly on entry and fade out on exit. Entry direction grows away from the nearest edge (a top menu opens downward, a bottom snackbar upward).
    - Across the screen edge (app bars, banners, navigation bar, rail and drawer, sheets): Android slides them while expanding or collapsing along an axis (emphasizing shape); iOS slides without changing shape. Co-planar side sheets shrink the content area. Bars can slide away while scrolling.
    - Entry location builds a spatial model: notifications from the top, the navigation drawer from the left, bottom sheets and the keyboard from the bottom (the easiest place to reach).
  - Skeleton loaders: placeholder shapes showing where content will appear, combined with other transitions to reduce perceived wait and stabilize layout. A subtle pulse sweeps from top-left to bottom-right (indeterminate); content fades in quickly on top once loaded.

## Applying transitions
- Qualities of good transitions:
  - Respect reduced-motion settings: replace big slides and scales with subtle fades, and turn off decorative effects (parallax, shape morph).
  - Consistent: the same pattern for the same situation, so apps feel like one family.
  - Stable layouts: skeleton loaders instead of content popping in or shifting.
  - Avoid jump cuts by default (disorienting), except where pure efficiency matters, such as opening a menu in a productivity app.
  - Coherent spatial model: don't switch a carousel between horizontal and vertical layouts across states.
  - One direction: group elements moving along a main axis; keep only key elements (heroes) persistent, not many independently moving parts.
  - Clean fades: fade out fully before fading in. If a crossfade is unavoidable, make it brief and hide it in the fastest phase. Don't slowly fade components over content (for example, bottom sheets); short fades are acceptable, as with a centered dialog.
  - Simple style: transitions are frequent and large, so no bouncy or flashy effects.
- Choosing a pattern:
  - Container transform: reserve for expressive hero moments, shallow expand-and-collapse hierarchies, and seamless element links (thumbnail to full image, opening a photo memory). Not for deep, utility hierarchies (too much motion); it needs custom implementation.
  - Forward and backward: use the platform defaults on Android and iOS (easy, kept current, simple).
  - Lateral: for peers in a set (tabs in a media library), sliding horizontally to hint at swiping. Don't add fades (it muddies the peer meaning and looks like forward/back). Never use it for hierarchy (too much motion, and it falsely implies peers).
  - Top level: a quick fade for navigation bar, rail and drawer. Not lateral (it implies swiping, which conflicts with carousel and list swipe gestures).
  - Enter and exit: for components that appear in context, either modal (dialog) or used alongside the main UI (a standard bottom sheet over a map). Not for hierarchy navigation.
