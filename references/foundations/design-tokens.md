# Design tokens and customization

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Customizing Material (customization overview)
- Dynamic color blends brand colors with personal color settings; enabling it keeps distinguishing brand colors while giving people control.
- The color system automatically handles contrast, legibility, interaction states and component structure; dynamic color also works on custom non-Material components.
- Sources: baseline scheme, user-generated dynamic color, custom colors.
- Build a custom theme so user-generated schemes can map onto it, with a fallback when dynamic color is off. Dynamic color can be applied selectively (e.g., only a profile screen).
- Either integrate existing brand parameters or build a new system from scratch; a dynamic color codelab exists.
- Material Theme Builder (Figma plugin): visualize, migrate to M3 color, generate color and type tokens as Figma styles, export to code formats including DSP (Design System Package, a cross-platform design-system file format).
- Custom schemes: input one source color (plus optional second/third, which influence the result) or a full brand palette; a single brand color generates complementary tones.
- Five key color groups: primary, secondary, tertiary, neutral, neutral variant; each source color generates a tonal palette that fills roles like primary, on-primary, primary container.

## Overview
- Tokens are named pointers to style values (color, font, measurement, or another token); use them instead of hardcoded values. Names describe use (e.g., md.comp.fab.primary.container.color = FAB container color); names stay stable when values change.
- A token = code-like name (e.g., md.ref.palette.secondary90) + value (e.g., a hex color, typeface, measurement, or another token).
- Benefits: single source of truth; system-wide theme changes (high-contrast palette, larger type scale for TV); designers and engineers share vocabulary; consistent propagation; trackable changes.
- Most useful when redesigning or starting fresh, serving several products/platforms, wanting easy future style updates, or using features like dynamic color; less useful for stable hardcoded apps or products without a design system.
- Token modules on the site show role → system token → reference token → baseline value. Component spec tables group tokens by state (enabled, disabled, hover…) then element (container, label text…), with columns name, token ID, description, context/value.
- Naming: dot-separated from general to specific: system prefix (md) → class (ref / sys / comp) → descriptive role words.
- Three classes:
  - Reference (ref): all available options; usually static values (or other refs); context-independent.
  - System (sys): purpose/role decisions; where theming happens — can point to different reference tokens per context (light/dark); should point to reference tokens, not raw values.
  - Component (comp; in development): element properties (container, label, icon, state values like size, shape, color, elevation); should point to sys/ref tokens; use a token whenever a choice is shared by similar components.
- Contexts: conditions that change a token's value (form factor, dark theme, dense layout, RTL); a context-tagged value overrides the default in that context.

## How to use tokens
- Baseline theme tokens downloadable as DSP (Design System Package JSON).
- Figma: Material Theme Builder plugin → Get started creates a material-theme with baseline values (light and dark tonal palettes and a default type scale as Figma styles); update colors via the plugin or edit Figma styles directly; apply styles in mock-ups rather than raw values; in a duplicated Material Design Kit, select components and "swap" to your generated styles; export tab produces code (e.g., Android, Jetpack Compose) as a zip.
