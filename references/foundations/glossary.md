# Glossary

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._


- Adaptive design: the UI changes based on known user, device or environment conditions (layout and component adaptation). Condition: the signal that triggers an adaptation.
- Color:
  - Baseline scheme: the default tones for the light and dark themes.
  - Dynamic color: a changeable color role that takes a user-generated scheme as input. It isn't just Theme Builder output.
  - User-generated scheme: built from the wallpaper or Android preset colors.
  - Source color: the single color all five key colors derive from.
  - Key color: a hue/chroma transformation of the source color that forms the basis of a tonal palette (a concept, not used in code).
  - Extended color: an extra color for custom roles such as brand expression or semantic meaning.
  - Tonal palette: a 13-tone range that roles map to.
  - Tone: lightness at a fixed hue and chroma.
  - Scheme: a mapping of roles to tones. A light scheme is not the same as a light theme.
- HCT (hue, chroma, tone): the color space behind dynamic color. Hue and chroma come from CAM16; tone is L* from CIELAB.
- Contrast: in accessibility terms, the tone difference. A difference of 40 guarantees a WCAG ratio ≥ 3.0; a difference of 50 guarantees ≥ 4.5.
- Customization: per-element or global (theme) changes reflecting an app, OEM or user. Theme: global set of styles (color, elevation, type). Material Theming: systematic brand customization. A dark theme involves elevation and state decisions, not just color.
- Mode: a binary system setting (focus mode, airplane mode, battery saver).
- Tokens: reference (md.ref…), system (md.sys…, e.g., secondary-container), component. A role is a token's short nickname (also called a slot). Context is a condition that switches values. Design attribute is the style aspect (color, font). Element is the part of a component (container, label). Value is the stored data.
- Guidelines vs specs: guidelines are illustrated usage and behavior; specs are annotated values and parameters.
- DSP: an open folder format created by Adobe for sharing design-system data.
- Material history: M1 (2014, archived); M2 (2018, Material Theming and Material Components code); M3 (2021, Material You features such as dynamic color); Material You is M3's personal, expressive style. Libraries: Android Views and Jetpack Compose; Flutter and Web support listed as in progress.
- Components defined in the glossary but without their own component pages: banner (prominent message with optional actions), data table, image list (organized image grid).
- XR: virtual reality or passthrough. Spatial: UI placed in 3D space. Orbiter: floating controls for spatial panels. Pane: the layout building block.
