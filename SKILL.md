---
name: "material-ui-3"
description: Design or build UI that follows Google's Material Design 3 (M3) and M3 Expressive, based on the guidance at m3.material.io (color roles, typography, shape, elevation, motion, states, adaptive layout, every component, Wear OS and XR). Use whenever the user asks for Material 3, Material You, M3 or M3 Expressive styling, Jetpack Compose Material3, MDC-Android, Flutter Material 3, Material Web, or "make it look like Material Design". A detector script scans the project so only the relevant guidance is loaded.
---

# Material Design 3

Every reference file is an own-words summary of the pages on m3.material.io as of December 2026: Foundations, Styles, Components (overview, specs, guidelines and accessibility tabs) and Develop. Only use what the files say. If something isn't covered, say so; don't make up Material values.

## Step 1: Work out what applies (always do this first)

Run the detector on the project, the task text, or both:

```bash
python3 <skill-dir>/scripts/detect_features.py <project_dir> --text "<what the user wants built>"
# no project yet:
python3 <skill-dir>/scripts/detect_features.py --text "<what the user wants built>"
```

It prints the following:
- **STACK**: Compose, MDC-Android, Flutter or web. This decides which M3 Expressive features exist:
  - Compose has all of them.
  - Flutter and web have none.
  - MDC-Android is in maintenance mode and has some.
  - Never put Expressive-only components (button groups, split button, FAB menu, loading indicator, toolbars, scroll fields, motion springs) into a Flutter or web build unless the user asks you to hand-build them.
- **CORE**: color, typography, shape, elevation, interaction states, accessibility, layout and platform status. Always read these.
- **FORM FACTORS** (watch, XR, desktop) and the extra files that come with them.
- **DETECTED FEATURES**: the components and topics found in the code or the request, with evidence.

Then:
1. Sanity-check the output. Drop false positives (for example, the word "tag" in unrelated code). Add any component the request clearly needs that the detector missed: one file per component under `references/components/`.
2. State the scope in one line, for example: "Compose, phone-first; loading color, type, shape, elevation, states, a11y, layout + FAB, chips, date picker."
3. Read only those files. Don't apply guidance from files that weren't selected. For example, a phone expense app gets no XR orbiters, no watch rules and no scroll fields.

## Step 2: Design or build

- **Tokens over raw values.** Use system tokens and color roles (`md.sys.color.*`, `MaterialTheme.colorScheme.*`, `--md-sys-color-*`) and the shape and type scales. Don't hard-code hex values or sizes. See `foundations/design-tokens.md`.
- **Color**:
  - Pair every container role with its "on" role.
  - Use the surface container roles for layering, and keep adjacent containers more than one step apart.
  - Use dynamic color where the platform supports it; otherwise use a static scheme from a source color.
- **Type**: use the 15-style baseline scale. The emphasized styles are only for selection, key actions and editorial moments.
- **Shape**: use the 10-step corner scale (none 0 → full). Nested shapes take inner radius = outer radius − padding. Use asymmetric inner corners for grouped items.
- **Elevation**: levels 0–5; resting components use 0–3. Show elevation mainly through tonal surfaces; use shadows only where needed.
- **States**: use state layers (hover 8%, focus 10%, pressed 10%, dragged 16%), with a visible focus indicator for keyboard users.
- **Layout**:
  - Design compact first, then adapt across the breakpoints in `foundations/layout.md`: compact, medium, expanded, large and extra-large.
  - Use panes, the navigation bar or rail, and the canonical layouts (list-detail, supporting pane, feed).
  - Mirror the layout for right-to-left languages.
- **Motion**: in Expressive (Compose), use the spring-based motion scheme (spatial vs effects springs; standard vs expressive). Transition patterns still use the legacy easing and duration tokens. See `styles/motion.md`.
- **Components**: follow each file's anatomy, colors, measurements, placement rules and do/don't guidance. Respect "no longer recommended" notes:
  - Use the docked toolbar instead of the bottom app bar.
  - Use the expanded navigation rail instead of the navigation drawer.
  - Use connected button groups instead of segmented buttons.
- **Writing**: follow `foundations/content-design.md` when the request includes copy, errors, notifications or alt text: sentence case, short and actionable.

## Step 3: Review checklist (run before handing back)

- [ ] Only selected reference files were applied; Expressive features match the stack.
- [ ] Colors come from roles and tokens; "on" pairs are correct; nothing is hard-coded.
- [ ] Text contrast is at least 4.5:1 (large text and graphics at least 3:1); clustered controls separate from the background at 3:1.
- [ ] Touch targets are at least 48×48dp (pointer targets at least 44dp) with at least 8dp between targets; density is not on by default.
- [ ] Hover, focus, pressed, dragged and disabled states exist; keyboard order and focus are logical; every icon-only control has an accessibility label.
- [ ] Type uses scale styles; shapes use scale tokens; nested radii are optically corrected.
- [ ] The layout works at compact, medium and expanded widths; navigation changes form (bar → rail) as specified; right-to-left mirrors correctly.
- [ ] Each component's do/don'ts are met: for example, one FAB per screen, at most one emphasized toolbar action, never a navigation bar together with a docked toolbar, labels never truncated in text fields.

## Reference index

- `foundations/`:
  - `accessibility.md`
  - `content-design.md`
  - `design-tokens.md` (tokens and customizing Material)
  - `desktop.md`
  - `glossary.md`
  - `interaction-states.md` (gestures, inputs, selection, states, state layers)
  - `layout.md` (adaptive design, scaffold, grids, spacing, density, breakpoints, RTL, canonical layouts)
  - `usability-expressive.md`
- `styles/`:
  - `color.md`
  - `elevation.md`
  - `icons.md`
  - `motion.md`
  - `shape.md`
  - `spacing.md`
  - `typography.md`
- `platforms/`:
  - `develop.md` (Compose, MDC-Android, Flutter and web status)
  - `watches-wear-os.md`
  - `xr.md`
- `components/`:
  - App bars, badges, bottom sheets, side sheets
  - Buttons, button groups, icon buttons, split button
  - FAB, extended FAB, FAB menu
  - Cards, carousel, divider, lists
  - Checkbox, radio button, switch, chips, sliders
  - Date pickers, time pickers, scroll fields
  - Dialogs, snackbar, tooltips, progress indicators, loading indicator
  - Menus, navigation bar, navigation rail, navigation drawer, tabs, toolbars
  - Search, text fields

## Coverage and gaps

- Covered: every Foundations, Styles and Components page (all four tabs), plus the Develop pages, as listed in the site's sitemap.
- Not captured: the site's token value tables, which are embedded modules that can't be read as page text. This means exact baseline hex values, per-style type sizes, many per-component dimensions and spring stiffness/damping numbers are missing. When exact values are needed, take them from the platform library (Compose `MaterialTheme`, Material Web tokens), Material Theme Builder or the Figma Design Kit. Don't guess.
