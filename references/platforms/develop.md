# Platform implementation status

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Jetpack Compose
- Compose Material 3 1.5.0 went stable on Nov 18, 2026, with expressive components, theming and accessibility improvements.
- Since May 2026, Material Android is Compose-first: new features (such as stable Expressive components) land in Compose.
- M3 Expressive has been available in Compose since May 2025, including the motion physics theming system.
- Compose also covers Wear OS and Android XR (see the watch and XR guidance).
- Resources the site points to: Compose Material 3 docs, the M2→M3 migration guide, theming in Compose, the Reply sample app, and adaptive navigation (rail, drawer, tabs).

## Android Views (MDC-Android)
- Maintenance mode: critical fixes only. Material Views 1.14 is the final stable release. Migrate to Compose for new features.
- Expressive was added in May 2025. Versions 1.11/1.12 brought new color options and carousel refinements.
- Resources: the GitHub docs, plus dynamic color and Material motion transition codelabs.

## Flutter
- Supports the original M3 components; **M3 Expressive is not available on Flutter**.
- Opt in with `ThemeData.useMaterial3 = true` for updated components, typography, color and elevation.
- Resources: the MDC-101 codelab, an animated responsive layout tutorial, canonical layouts via the `adaptive_scaffold` package, and the Basil and Wonderous samples.

## Web
- Material Web Components (MWC, "Material Web 2.0") are in maintenance mode with no updates; **M3 Expressive is not implemented on web**.
- Works in any framework; theming covers color, typography and styles.
- Angular Material also implements M3, though it may differ from MWC and these guidelines.

## Expressive availability seen on component pages (summary)
- Toolbars: Compose and MDC Expressive available; Flutter has the bottom app bar only; web unavailable.
- Search: Compose Expressive available; MDC Expressive and web unavailable; Flutter baseline available.
- Scroll fields: Compose Expressive only.
